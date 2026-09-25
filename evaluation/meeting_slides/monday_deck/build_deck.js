const pptxgen = require("pptxgenjs");
const path = require("path");

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.3 x 7.5in

// ---------------------------------------------------------
// UGent FEA huisstijl -- waarden EXTRACTED uit het echte sjabloon
// (DajoCriel_Tussentijds.pptx: ppt/theme/theme1.xml + media/), niet geschat.
// ---------------------------------------------------------
const BLUE = "1E64C8";        // officiële UGent-blauw
const SOFT_BLUE = "E9F0FA";   // lichte tint (theme accent)
const HEADER_BLUE = "8BBEE8"; // faculteitsheader-tint
const INK = "000000";
const GREY = "A6A6A6";        // inactieve agenda-items
const WHITE = "FFFFFF";
const GOOD = "1C9E56";
const CORAL = "D0392B";
const AMBER = "E08E00";

const FONT = "Arial"; // exact zoals het sjabloon (theme1.xml: a:latin typeface="Arial")

const A = path.join(__dirname, "assets");
const LOGO = path.join(A, "ugent_logo.png");
const FACULTY = path.join(A, "faculty_header.png");
const ICON_BOARD = path.join(A, "icon_board.png");     // context/architectuur
const ICON_WALL = path.join(A, "icon_wall.png");       // methodologie/resultaten
const ICON_TRIANGLE = path.join(A, "icon_triangle.png"); // beperkingen
const ICON_CLIPBOARD = path.join(A, "icon_clipboard.png"); // volgende stappen

const AGENDA = [
  { label: "Context & architecture", icon: ICON_BOARD },
  { label: "Evaluation methodology & results", icon: ICON_WALL },
  { label: "Reflection & limitations", icon: ICON_TRIANGLE },
  { label: "Next steps", icon: ICON_CLIPBOARD },
];

function footer(slide, pageNum) {
  slide.addImage({ path: LOGO, x: 0.5, y: 6.85, w: 0.85, h: 0.55 });
  slide.addText(`${pageNum}`, {
    x: 12.7, y: 7.15, w: 0.5, h: 0.3, fontFace: FONT, fontSize: 11, color: BLUE,
    align: "right", isTextBox: true, margin: 0,
  });
}

function sectionIcon(slide, iconPath) {
  slide.addImage({ path: iconPath, x: 12.35, y: 0.35, w: 0.7, h: 0.7 });
}

function titleBar(slide, title) {
  slide.background = { color: WHITE };
  slide.addText(title.toUpperCase(), {
    x: 0.5, y: 0.3, w: 11.5, h: 0.8, fontFace: FONT, fontSize: 30, bold: false,
    color: BLUE, isTextBox: true, margin: 0,
  });
}

// ===========================================================
// Slide 1 -- Titel (blauwe banner, zoals sjabloon-slide 2)
// ===========================================================
{
  const s = pres.addSlide();
  s.background = { color: WHITE };
  s.addImage({ path: FACULTY, x: 0.5, y: 0.35, w: 3.6, h: 0.6 });
  s.addShape("rect", { x: 0, y: 1.35, w: 13.33, h: 4.2, fill: { color: BLUE }, line: { type: "none" } });
  s.addText("EVALUATING AN AUTONOMOUS AI RESEARCH PIPELINE", {
    x: 0.9, y: 3.25, w: 11.5, h: 1.1, fontFace: FONT, fontSize: 30, color: WHITE,
    isTextBox: true, margin: 0,
  });
  s.addText("Dajo Criel", {
    x: 0.9, y: 4.35, w: 8, h: 0.5, fontFace: FONT, fontSize: 18, color: SOFT_BLUE,
    isTextBox: true, margin: 0,
  });
  s.addText("Promotor: Prof. dr. Ir. Pieter Simoens", {
    x: 0.9, y: 5.05, w: 8, h: 0.4, fontFace: FONT, fontSize: 13, color: SOFT_BLUE,
    isTextBox: true, margin: 0,
  });
  s.addImage({ path: LOGO, x: 0.5, y: 5.95, w: 1.1, h: 0.75 });
}

// ===========================================================
// Agenda helper -- reused as echte agenda EN als sectiemarker
// (activeIdx = -1 -> alles even zwaar; anders 1 item zwart/bold, rest grijs)
// ===========================================================
function agendaSlide(activeIdx, pageNum) {
  const s = pres.addSlide();
  titleBar(s, "Content");
  const y0 = 1.9, rowH = 0.95;
  AGENDA.forEach((item, i) => {
    const y = y0 + i * rowH;
    const active = activeIdx === -1 || activeIdx === i;
    s.addImage({ path: item.icon, x: 0.8, y: y, w: 0.55, h: 0.55, transparency: active ? 0 : 55 });
    s.addText(`${i + 1}`, {
      x: 1.7, y: y, w: 0.5, h: 0.55, fontFace: FONT, fontSize: 22, valign: "middle",
      color: active ? INK : GREY, isTextBox: true, margin: 0,
    });
    s.addText(item.label, {
      x: 2.3, y: y, w: 9, h: 0.55, fontFace: FONT, fontSize: 22, valign: "middle",
      color: active ? INK : GREY, bold: active && activeIdx !== -1, isTextBox: true, margin: 0,
    });
  });
  footer(s, pageNum);
  return s;
}

// ===========================================================
// Bullet-contentslide helper (titel + icoon rechtsboven + bullets)
// ===========================================================
function bulletSlide(title, icon, bullets, pageNum, opts = {}) {
  const s = pres.addSlide();
  titleBar(s, title);
  sectionIcon(s, icon);
  const items = bullets.map((b, i) => ({
    text: b, options: { bullet: { code: "2022" }, color: INK, breakLine: i < bullets.length - 1, paraSpaceAfter: 14 },
  }));
  s.addText(items, {
    x: 0.9, y: 1.8, w: opts.narrow ? 7.2 : 11.5, h: 4.6, fontFace: FONT, fontSize: 18,
    valign: "top", isTextBox: true, margin: 0,
  });
  footer(s, pageNum);
  return s;
}

// ===========================================================
// 2 -- Echte agenda
// ===========================================================
agendaSlide(-1, 2);

// ===========================================================
// 3 -- Sectiemarker 1: Context & architecture
// ===========================================================
agendaSlide(0, 3);

// ===========================================================
// 4 -- Context / motivatie
// ===========================================================
bulletSlide(
  "Context",
  ICON_BOARD,
  [
    "AI systems can already write code, read papers, analyze results",
    "But conducting an entire research project — literature, hypothesis, experiment, execution, writing, grading — with zero human intervention?",
    "That is the question this thesis builds and tests a system to answer",
  ],
  4
);

// ===========================================================
// 5 -- Onderzoeksvraag
// ===========================================================
bulletSlide(
  "Research Question",
  ICON_BOARD,
  [
    "Can an AI system autonomously conduct a complete CS research cycle, end to end?",
    "If so: does it produce something scientifically meaningful — and is it practical (cost, reliability)?",
    "This talk covers how the system is evaluated, and what the evidence shows so far",
  ],
  5
);

// ===========================================================
// 6 -- Architectuuroverzicht (eigen diagram, shapes)
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Pipeline Architecture");
  sectionIcon(s, ICON_BOARD);
  const stages = ["Literature\nstudy", "Hypothesis &\nprogramme", "Experiment\ndesign", "Execution\n(sandbox)", "Interpretation", "Thesis\nwriting", "Grading"];
  const boxW = 1.55, gap = 0.22, startX = 0.6, y = 2.5, boxH = 1.1;
  stages.forEach((label, i) => {
    const x = startX + i * (boxW + gap);
    s.addShape("roundRect", { x, y, w: boxW, h: boxH, rectRadius: 0.06, fill: { color: SOFT_BLUE }, line: { color: BLUE, width: 1.25 } });
    s.addText(label, { x, y, w: boxW, h: boxH, align: "center", valign: "middle", fontFace: FONT, fontSize: 11.5, color: BLUE, bold: true, isTextBox: true, margin: 2 });
    if (i < stages.length - 1) {
      s.addText("→", { x: x + boxW, y: y, w: gap, h: boxH, align: "center", valign: "middle", fontFace: FONT, fontSize: 16, color: BLUE, isTextBox: true, margin: 0 });
    }
  });
  // zelfcorrectie-lus pijl terug
  s.addShape("bentConnector3", {
    x: startX + 2 * (boxW + gap) + boxW / 2, y: y + boxH, w: (boxW + gap) * 1.5, h: 0.7,
    flipV: true, line: { color: AMBER, width: 2, dashType: "dash", endArrowType: "triangle" },
  });
  s.addText("self-correction loop (design ↔ execution)", {
    x: startX + 1.8, y: y + boxH + 0.15, w: 5, h: 0.4, fontFace: FONT, fontSize: 11, italic: true, color: AMBER, isTextBox: true, margin: 0,
  });
  s.addText([
    { text: "No stage runs without a check", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 8 } },
    { text: "Design and quality loops retry automatically on failure", options: { bullet: true, color: INK, breakLine: true } },
    { text: "A rejected hypothesis is never redesigned to force a better result (anti p-hacking)", options: { bullet: true, color: INK, breakLine: true } },
    { text: "Sandboxed, isolated code execution for every experiment", options: { bullet: true, color: INK } },
  ], { x: 0.9, y: 4.6, w: 11.5, h: 1.9, fontFace: FONT, fontSize: 15, valign: "top", isTextBox: true, margin: 0 });
  footer(s, 6);
}

// ===========================================================
// 7 -- Sectiemarker 2: Evaluation methodology & results
// ===========================================================
agendaSlide(1, 7);

// ===========================================================
// 8 -- Waarom empirisch evalueren (A+B+G driehoek)
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Why Evaluate Empirically?");
  sectionIcon(s, ICON_WALL);
  const items = [
    { g: "A", q: "Does the process work\nas designed?", icon: ICON_BOARD },
    { g: "B", q: "Does it produce something\na trivial prompt can't?", icon: ICON_WALL },
    { g: "G", q: "Is it practical\nto actually use?", icon: ICON_CLIPBOARD },
  ];
  const colW = 3.7, gap = 0.4, x0 = 0.9, y0 = 2.1;
  items.forEach((it, i) => {
    const x = x0 + i * (colW + gap);
    s.addShape("roundRect", { x, y: y0, w: colW, h: 3.3, rectRadius: 0.08, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    s.addImage({ path: it.icon, x: x + (colW - 0.7) / 2, y: y0 + 0.35, w: 0.7, h: 0.7 });
    s.addText(it.g, { x, y: y0 + 1.15, w: colW, h: 0.5, align: "center", fontFace: FONT, fontSize: 26, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText(it.q, { x: x + 0.25, y: y0 + 1.75, w: colW - 0.5, h: 1.2, align: "center", fontFace: FONT, fontSize: 14, color: INK, isTextBox: true, margin: 0 });
  });
  s.addText("Each alone is arguable. Together: it works (A), on something trivial prompting can't match (B), affordably (G).", {
    x: 0.9, y: 5.7, w: 11.5, h: 0.6, align: "center", italic: true, fontFace: FONT, fontSize: 14, color: BLUE, isTextBox: true, margin: 0,
  });
  footer(s, 8);
}

// ===========================================================
// 9 -- Item A: kerncijfers
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Item A — Process Metrics");
  sectionIcon(s, ICON_WALL);
  const stats = [
    { v: "92%", l: "Success rate" },
    { v: "21 min", l: "Avg. run time" },
    { v: "95%", l: "Design loop, eventual (from 74%)" },
    { v: "5%", l: "Strict quality gate met" },
  ];
  const w = 2.75, gap = 0.3, x0 = 0.9, y0 = 2.4;
  stats.forEach((st, i) => {
    const x = x0 + i * (w + gap);
    s.addShape("roundRect", { x, y: y0, w, h: 2.2, rectRadius: 0.08, fill: { color: WHITE }, line: { color: SOFT_BLUE, width: 2 } });
    s.addText(st.v, { x: x + 0.15, y: y0 + 0.25, w: w - 0.3, h: 1.0, fontFace: FONT, fontSize: 34, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText(st.l, { x: x + 0.15, y: y0 + 1.35, w: w - 0.3, h: 0.7, fontFace: FONT, fontSize: 12.5, color: INK, isTextBox: true, margin: 0 });
  });
  s.addText("13 complete pipeline runs, mechanically evaluated from logged process data.", {
    x: 0.9, y: 5.0, w: 11.5, h: 0.5, italic: true, fontFace: FONT, fontSize: 13, color: GREY, isTextBox: true, margin: 0,
  });
  footer(s, 9);
}

// ===========================================================
// 10 -- Item A chart: zelfcorrectie-lus
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Does the Self-Correction Loop Help?");
  sectionIcon(s, ICON_WALL);
  s.addChart("bar", [
    { name: "First attempt", labels: ["Design loop", "Quality loop"], values: [74, 0] },
    { name: "Eventual", labels: ["Design loop", "Quality loop"], values: [95, 5] },
  ], {
    x: 0.7, y: 1.85, w: 7.0, h: 4.3, barDir: "col", barGapWidthPct: 40,
    showTitle: false, showLegend: true, legendPos: "b", legendColor: INK, legendFontSize: 12,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 12, dataLabelFormatCode: '0"%"',
    catAxisLabelColor: INK, catAxisLabelFontSize: 13, showValAxis: false, valAxisMaxVal: 110,
    valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [GREY, BLUE], dataBorder: { pt: 0 },
  });
  s.addText([
    { text: "Design loop", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 6 } },
    { text: "74% → 95% — clearly works", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 16 } },
    { text: "Quality loop", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 6 } },
    { text: "0% → 5% — helps, but the strict gate (full fidelity + conclusive verdict) is rarely met", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 16 } },
    { text: "Root cause traced to sandbox limits (fixed since) and LLM retry reliability", options: { bullet: true, color: BLUE, italic: true } },
  ], { x: 8.1, y: 2.0, w: 4.6, h: 4.2, fontFace: FONT, fontSize: 13.5, valign: "top", isTextBox: true, margin: 0 });
  footer(s, 10);
}

// ===========================================================
// 11 -- Item B: concreet voorbeeld (echt vs. nep)
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Item B — A Concrete Example");
  sectionIcon(s, ICON_WALL);
  s.addText("Same topic (object detection on edge GPUs), same day, both GPT-4o.", {
    x: 0.9, y: 1.15, w: 11.5, h: 0.4, italic: true, fontFace: FONT, fontSize: 13, color: GREY, isTextBox: true, margin: 0,
  });
  const colW = 5.75, y0 = 1.75, h = 4.7;
  // Naive baseline
  s.addShape("roundRect", { x: 0.6, y: y0, w: colW, h, rectRadius: 0.08, fill: { color: "FBEAEA" }, line: { color: CORAL, width: 1.5 } });
  s.addText("✕  Naive prompt", { x: 0.9, y: y0 + 0.25, w: colW - 0.6, h: 0.5, fontFace: FONT, fontSize: 18, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  s.addText("No dataset, no model, no run — one text completion:", { x: 0.9, y: y0 + 0.85, w: colW - 0.6, h: 0.4, fontFace: FONT, fontSize: 12.5, italic: true, color: INK, isTextBox: true, margin: 0 });
  const tbl1 = [
    [{ text: "Model", options: { bold: true, fill: { color: "F6D5D2" } } }, { text: "mAP %", options: { bold: true, fill: { color: "F6D5D2" } } }, { text: "Latency ms", options: { bold: true, fill: { color: "F6D5D2" } } }],
    ["YOLOv3", "55.3", "65"], ["MobileNetV2", "57.8", "32"], ["TinySSD", "53.6", "28"], ["\"Proposed\"", "58.2", "24"],
  ];
  s.addTable(tbl1, { x: 0.9, y: y0 + 1.35, w: colW - 0.6, h: 1.6, fontFace: FONT, fontSize: 12, color: INK, border: { type: "solid", color: "F0C4C0", pt: 1 }, autoPage: false });
  s.addText("Invented numbers — nothing behind them. 27 fabricated quantitative claims found across 6 topics.", {
    x: 0.9, y: y0 + 3.15, w: colW - 0.6, h: 0.9, fontFace: FONT, fontSize: 12.5, color: INK, isTextBox: true, margin: 0,
  });

  const x2 = 0.6 + colW + 0.4;
  s.addShape("roundRect", { x: x2, y: y0, w: colW, h, rectRadius: 0.08, fill: { color: "E5F5EC" }, line: { color: GOOD, width: 1.5 } });
  s.addText("✓  Pipeline", { x: x2 + 0.3, y: y0 + 0.25, w: colW - 0.6, h: 0.5, fontFace: FONT, fontSize: 18, bold: true, color: GOOD, isTextBox: true, margin: 0 });
  s.addText("Code generated, actually executed in a sandbox:", { x: x2 + 0.3, y: y0 + 0.85, w: colW - 0.6, h: 0.4, fontFace: FONT, fontSize: 12.5, italic: true, color: INK, isTextBox: true, margin: 0 });
  const tbl2 = [
    [{ text: "Metric", options: { bold: true, fill: { color: "CBEBD7" } } }, { text: "Baseline", options: { bold: true, fill: { color: "CBEBD7" } } }, { text: "Experimental", options: { bold: true, fill: { color: "CBEBD7" } } }],
    ["Latency (s/img)", "0.0352", "0.0200"], ["Accuracy", "74.8%", "80.1%"],
  ];
  s.addTable(tbl2, { x: x2 + 0.3, y: y0 + 1.35, w: colW - 0.6, h: 0.9, fontFace: FONT, fontSize: 12, color: INK, border: { type: "solid", color: "AEE0C0", pt: 1 }, autoPage: false });
  s.addText("Openly flags its own limits: synthetic data, mock implementation (no GPU/ML framework in sandbox at the time — since fixed). 61/61 citations arXiv-verified as real.", {
    x: x2 + 0.3, y: y0 + 2.55, w: colW - 0.6, h: 1.5, fontFace: FONT, fontSize: 12.5, color: INK, isTextBox: true, margin: 0,
  });
  footer(s, 11);
}

// ===========================================================
// 12 -- Item B: baseline-kritiek + sterkere test als vervolg
// ===========================================================
bulletSlide(
  "Item B — Strengthening the Comparison",
  ICON_WALL,
  [
    "Fair critique received: a naive \"write a thesis\" prompt is an easy baseline to beat",
    "The core point still holds regardless of sophistication: a prompt with no code execution cannot report real numbers — by construction",
    "Planned next: compare against a code-capable agentic baseline (e.g. GPT-5.3-Codex / GPT-6 Sol), which CAN execute code — a fairer, harder test",
    "This is already informing the pipeline itself: code_generation was just switched to GPT-6 Sol for exactly this reason",
  ],
  12
);

// ===========================================================
// 13 -- Item G: kost
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Item G — Cost");
  sectionIcon(s, ICON_WALL);
  const stages = [
    ["Literature — hallucination check", 2.29], ["Literature — extraction", 2.19],
    ["Code generation", 0.93], ["Thesis writing", 0.90], ["Grading", 0.59],
    ["Interpretation", 0.36], ["Chapter writing", 0.31], ["Experiment design", 0.31],
  ];
  s.addChart("bar", [{ name: "Cost ($, total across 6 runs)", labels: stages.map(r => r[0]), values: stages.map(r => r[1]) }], {
    x: 0.6, y: 1.85, w: 7.6, h: 4.4, barDir: "bar", barGapWidthPct: 35,
    showTitle: false, showLegend: false, showValue: true, dataLabelPosition: "outEnd",
    dataLabelColor: INK, dataLabelFontSize: 11, dataLabelFormatCode: '"$"0.00',
    catAxisLabelColor: INK, catAxisLabelFontSize: 11.5, showValAxis: false,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, chartColors: [BLUE], dataBorder: { pt: 0 },
  });
  s.addShape("roundRect", { x: 8.55, y: 2.1, w: 4.15, h: 1.9, rectRadius: 0.08, fill: { color: BLUE }, line: { type: "none" } });
  s.addText("$1.36", { x: 8.55, y: 2.3, w: 4.15, h: 1.0, align: "center", fontFace: FONT, fontSize: 42, bold: true, color: WHITE, isTextBox: true, margin: 0 });
  s.addText("avg. cost per complete,\nautonomously generated thesis", { x: 8.55, y: 3.25, w: 4.15, h: 0.7, align: "center", fontFace: FONT, fontSize: 12, color: SOFT_BLUE, isTextBox: true, margin: 0 });
  s.addText([
    { text: "$8.17 total across 6 complete runs", options: { bullet: true, color: INK, breakLine: true } },
    { text: "GPT-4o list pricing, already-logged tokens — zero new spend", options: { bullet: true, color: INK, breakLine: true } },
    { text: "Literature-checking dominates cost, not the \"heavy reasoning\" steps", options: { bullet: true, color: INK } },
  ], { x: 8.55, y: 4.3, w: 4.15, h: 2.0, fontFace: FONT, fontSize: 12.5, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 8 });
  footer(s, 13);
}

// ===========================================================
// 14 -- Sectiemarker 3: Reflection & limitations
// ===========================================================
agendaSlide(2, 14);

// ===========================================================
// 15 -- Belangrijkste inzichten
// ===========================================================
bulletSlide(
  "Key Insights",
  ICON_TRIANGLE,
  [
    "A more specific topic clearly helps design quality (17% → 67% first-try approval) — but does not fix execution fidelity on its own",
    "The self-correction loop measurably rescues failing designs (+21 points) — it is not decorative",
    "Reliability, not just capability, gates progress: missing tools and retry inconsistency blocked results more than raw model ability",
    "Concrete, targeted fixes (sandbox tooling, retry prompts) closed real, evidence-based gaps — not guessed ones",
  ],
  15
);

// ===========================================================
// 16 -- Beperkingen
// ===========================================================
bulletSlide(
  "Limitations — Stated Honestly",
  ICON_TRIANGLE,
  [
    "N=1 per new topic combination — indicative, not statistically robust",
    "One topic, one run — reproducibility across repeated runs not yet tested",
    "Naive baseline is an easy comparison; a stronger, code-capable baseline is planned",
    "Citation fabrication was not verified one-by-one for every run (API rate limits)",
  ],
  16
);

// ===========================================================
// 17 -- Human evaluation (NIEUW, expliciet gevraagd)
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Introducing: Human Evaluation");
  sectionIcon(s, ICON_TRIANGLE);
  s.addText("Every result so far is either mechanical (logged process data) or LLM-judged. The next planned layer: real human judgment.", {
    x: 0.9, y: 1.5, w: 11.5, h: 0.6, italic: true, fontFace: FONT, fontSize: 14, color: GREY, isTextBox: true, margin: 0,
  });
  const items = [
    { t: "What", d: "Expert raters score scientific validity, writing quality, depth of literature integration, honesty about limitations" },
    { t: "Blind", d: "Raters don't know if they're reading pipeline or baseline output — removes bias" },
    { t: "Why it matters", d: "Mechanical metrics show the process works; human judgment tests whether the output is actually good research" },
  ];
  const y0 = 2.3, rowH = 1.35;
  items.forEach((it, i) => {
    const y = y0 + i * rowH;
    s.addShape("roundRect", { x: 0.9, y, w: 11.5, h: 1.1, rectRadius: 0.06, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    s.addText(it.t.toUpperCase(), { x: 1.2, y, w: 2.2, h: 1.1, valign: "middle", fontFace: FONT, fontSize: 14, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText(it.d, { x: 3.5, y, w: 8.6, h: 1.1, valign: "middle", fontFace: FONT, fontSize: 13.5, color: INK, isTextBox: true, margin: 0 });
  });
  footer(s, 17);
}

// ===========================================================
// 18 -- Sectiemarker 4: Next steps
// ===========================================================
agendaSlide(3, 18);

// ===========================================================
// 19 -- Roadmap
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Roadmap");
  sectionIcon(s, ICON_CLIPBOARD);
  const steps = [
    { n: "Now", t: "Stronger baseline comparison", d: "code-capable agentic model (GPT-5.3-Codex / GPT-6 Sol) instead of a naive prompt" },
    { n: "Next", t: "Reproducibility (item F)", d: "repeat the same topic multiple times — directly resolves the current N=1 limitation" },
    { n: "In parallel", t: "Human evaluation (item D)", d: "arranging rater + blind rubric now — longest lead time of all remaining items" },
    { n: "Later", t: "Ablation studies (item C)", d: "disable one mechanism at a time (e.g. the retry loop) to isolate its real contribution" },
  ];
  const y0 = 1.9, rowH = 1.1;
  steps.forEach((st, i) => {
    const y = y0 + i * rowH;
    s.addShape("roundRect", { x: 0.6, y, w: 12.1, h: 0.95, rectRadius: 0.06, fill: { color: i === 0 ? SOFT_BLUE : WHITE }, line: { color: SOFT_BLUE, width: 1.5 } });
    s.addText(st.n.toUpperCase(), { x: 0.9, y, w: 1.6, h: 0.95, valign: "middle", fontFace: FONT, fontSize: 11, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText(st.t, { x: 2.6, y, w: 4.1, h: 0.95, valign: "middle", fontFace: FONT, fontSize: 14, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(st.d, { x: 6.9, y, w: 5.6, h: 0.95, valign: "middle", fontFace: FONT, fontSize: 12, color: GREY, isTextBox: true, margin: 0 });
  });
  footer(s, 19);
}

// ===========================================================
// 20 -- Afsluiter (banner, zoals titelslide)
// ===========================================================
{
  const s = pres.addSlide();
  s.background = { color: WHITE };
  s.addImage({ path: FACULTY, x: 0.5, y: 0.35, w: 3.6, h: 0.6 });
  s.addShape("rect", { x: 0, y: 1.35, w: 13.33, h: 4.2, fill: { color: BLUE }, line: { type: "none" } });
  s.addText("THANK YOU", {
    x: 0.9, y: 3.15, w: 11, h: 1.0, fontFace: FONT, fontSize: 36, bold: true, color: WHITE, isTextBox: true, margin: 0,
  });
  s.addText("Questions & discussion", {
    x: 0.9, y: 4.15, w: 8, h: 0.5, fontFace: FONT, fontSize: 18, color: SOFT_BLUE, isTextBox: true, margin: 0,
  });
  s.addImage({ path: LOGO, x: 0.5, y: 5.95, w: 1.1, h: 0.75 });
}

pres.writeFile({ fileName: "DajoCriel_Maandag.pptx" }).then(() => {
  console.log("Written: DajoCriel_Maandag.pptx");
});
