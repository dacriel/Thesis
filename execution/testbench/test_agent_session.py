"""Offline test van de job-/sessielogica van de agent-uitvoerder met een NEP-Docker (het script draait
lokaal met python i.p.v. in een container). Controleert: status tijdens draaien, kill, weigeren van een
tweede run, finale run + output.json, syntaxfout, vangnetten. Draaien: python execution/testbench/test_agent_session.py"""
import json, os, subprocess, sys, tempfile, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "execution"), os.path.join(ROOT, "sandbox"), ROOT]
os.chdir(ROOT)

import agent_executor as ae  # eerst importeren: asyncio erft subprocess.Popen en mag niet gepatcht zijn

_real_popen, _real_run = subprocess.Popen, subprocess.run
_procs = {}

def fake_popen(cmd, **kw):
    if cmd[0] != "docker":
        return _real_popen(cmd, **kw)
    name = cmd[cmd.index("--name") + 1]
    mount = [c for c in cmd if c.endswith(":/app")][0][:-5]
    p = _real_popen([sys.executable, "-u", os.path.join(mount, "script.py")], cwd=mount, **kw)
    _procs[name] = p
    return p

def fake_run(cmd, **kw):
    if cmd[0] == "docker" and cmd[1] == "kill":
        _procs[cmd[2]].kill()
        return subprocess.CompletedProcess(cmd, 0, "", "")
    if cmd[0] == "docker" and cmd[1] == "stats":
        return subprocess.CompletedProcess(cmd, 0, "CPU 99.00%, geheugen 50MiB / 2GiB", "")
    return _real_run(cmd, **kw)

subprocess.Popen, subprocess.run = fake_popen, fake_run

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

s = ae._Session(allow_network=False, workdir=tempfile.mkdtemp())

# 1. korte verkenning
r = s.handle("run_python", {"code": "print('hallo wereld')", "wait_s": 30})
check("verkenning slaagt", r.startswith("[OK") and "hallo wereld" in r, r)

# 2. lange run: nog bezig -> status; tweede run geweigerd; kill
r = s.handle("run_python", {"code": "import time\nfor i in range(1000):\n    print('tick', i, flush=True); time.sleep(0.5)\n", "wait_s": 3})
check("status tijdens draaien", r.startswith("[LOOPT NOG]") and "tick" in r and "CPU 99.00%" in r, r)
r2 = s.handle("run_python", {"code": "print(1)"})
check("tweede run geweigerd zolang er een loopt", r2.startswith("[GEWEIGERD]"), r2)
r3 = s.handle("check_job", {"wait_s": 2})
check("check_job toont opnieuw status", r3.startswith("[LOOPT NOG]"), r3)
r4 = s.handle("kill_job", {})
check("kill_job geeft gestopt-melding", "[GESTOPT]" in r4 or "MISLUKT" in r4, r4)
check("geen lopende run meer", s.job is None)
check("check_job zonder run", s.handle("check_job", {}).startswith("[GEEN LOPENDE RUN]"))

# 3. eindrun die output.json schrijft + tijdens draaien gecontroleerd
code = "import json,time\nfor i in range(3):\n    print('seed',i,flush=True); time.sleep(1)\njson.dump({'dataset_used':'x','deviations':[],'acc':0.9}, open('/app/output.json','w'))\n"
code = code.replace('/app/output.json', 'output.json')   # nep-docker: cwd = de run-map, dus relatief pad
r = s.handle("submit_final", {"code": code, "wait_s": 1})
check("eindrun nog bezig na 1s", r.startswith("[LOOPT NOG]"), r)
r = s.handle("check_job", {"wait_s": 20})
check("eindrun geslaagd met output", r.startswith("[EINDRUN GESLAAGD") and "0.9" in r, r)
check("succes vastgelegd", s.best_success is not None and s.best_success["output"]["acc"] == 0.9)
check("attempts_log gevuld", len(s.attempts_log) == 1 and s.attempts_log[0]["success"])

# 4. syntaxfout: geen container
r = s.handle("submit_final", {"code": "def f(:\n  pass"})
check("syntaxfout meteen gemeld", r.startswith("[EINDRUN MISLUKT") and "SYNTAXFOUT" in r, r)
check("geen job na syntaxfout", s.job is None)

# 5. crash in eindrun
r = s.handle("submit_final", {"code": "raise ValueError('boem')", "wait_s": 20})
check("crash gemeld met foutcontext", r.startswith("[EINDRUN MISLUKT") and "ValueError" in r, r)

# 6. vangnet indieningen
ae.MAX_SUBMITS = s.submits
check("vangnet indieningen", s.handle("submit_final", {"code": "print(1)"}).startswith("[GEWEIGERD]"))

# 7. shutdown ruimt een lopende job op
s2 = ae._Session(False, tempfile.mkdtemp())
s2.handle("run_python", {"code": "import time; time.sleep(60)", "wait_s": 1})
j = s2.job; s2.shutdown()
check("shutdown stopt lopende job", s2.job is None and j.poll() is not None)

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
