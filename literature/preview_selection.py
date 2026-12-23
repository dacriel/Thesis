"""Goedkope selectietest van de literatuurstudie (27 okt 2026): outline + standaardwerken verifiëren + zoeken +
relevantie scoren + selecteren, ZONDER de dure extractie per paper. Toont per subonderwerp wat er geselecteerd
zou worden. Kost: één outline-aanroep + één korte relevantie-aanroep per kandidaat (~€0,30-0,50).

    python literature/preview_selection.py "<onderwerp>" [--outline outputs/literature/outlines/outline_....json]"""
import argparse
import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import llm_providers  # noqa: E402
import paths  # noqa: E402
from generate_outline import generate_outline, load_outline  # noqa: E402
import run_chapter_pipeline as rcp  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("topic")
    ap.add_argument("--outline", help="bestaande outline gebruiken i.p.v. een nieuwe te genereren")
    ap.add_argument("--per-subsection", type=int, default=5)
    args = ap.parse_args()

    outline = load_outline(args.outline) if args.outline else generate_outline(args.topic)
    print(f"Kerntermen: {outline.get('core_terms')}")
    for s in outline["subsections"]:
        print(f"  {s['order']}. {s['title']}  {s['search_queries']}")
    seminal_by_order, seminal_log = rcp.verify_seminal_works(outline)
    for e in seminal_log:
        print(f"    [{e['status']}] {e['title']} ({e.get('first_author')}, {e.get('year')})")

    preview = {"topic": args.topic, "outline": outline, "seminal_works": seminal_log, "subsections": {}}
    for s in sorted(outline["subsections"], key=lambda s: s["order"]):
        try:
            results, stats = rcp.run_subsection(s, args.topic, {}, papers_per_subsection=args.per_subsection,
                                                seminal=seminal_by_order.get(s["order"]), extract=False)
        except rcp.SubsectionSearchError as e:
            print(f"  zoeken mislukt: {e}")
            continue
        chosen = [r for r in results if r["relevant"]]
        preview["subsections"][s["title"]] = {"stats": stats, "selected": [
            {k: r.get(k) for k in ("title", "published_year", "seminal", "work_type", "relevance", "paper_id")}
            | {"cited_by": (r.get("publication_check") or {}).get("cited_by_count"),
               "peer_reviewed": (r.get("publication_check") or {}).get("is_likely_peer_reviewed")}
            for r in chosen]}

    print("\n" + "=" * 80 + "\nSELECTIE PER SUBONDERWERP\n" + "=" * 80)
    for title, sub in preview["subsections"].items():
        print(f"\n## {title}  ({sub['stats']['n_candidates']} kandidaten gescoord)")
        for p in sub["selected"]:
            print(f"  {p['relevance']['score']}/5 {'*' if p['seminal'] else ' '} {p['published_year']} "
                  f"cit={p['cited_by']} {p['work_type'] or ''}  {p['title'][:110]}")
    usage = llm_providers.summarize_usage_by_stage()
    total = sum(v.get("cost_usd", 0) for v in usage.values())
    print(f"\n(* = geverifieerd standaardwerk)   Geschatte kost: ${total:.2f} (~€{total * llm_providers.EUR_PER_USD:.2f})")
    os.makedirs(paths.SELECTION_PREVIEWS, exist_ok=True)
    path = f"{paths.SELECTION_PREVIEWS}/preview_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    preview["usage"] = usage
    with open(path, "w", encoding="utf-8") as f:
        json.dump(preview, f, indent=2, ensure_ascii=False)
    print(f"Opgeslagen: {path}")


if __name__ == "__main__":
    main()
