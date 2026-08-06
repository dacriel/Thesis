import os
from dotenv import load_dotenv
from openai import OpenAI
import arxiv
import json
from datetime import datetime

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ---------------------------------------------------------
# STAP 1: Retrieval — betere arXiv-query met AND-combinatie
# ---------------------------------------------------------

def build_and_query(terms: list[str], field: str = "all") -> str:
    """
    Bouwt een AND-query waarbij elke term afzonderlijk moet voorkomen.
    field kan zijn: 'all', 'ti' (titel), 'abs' (abstract), 'cat' (categorie)
    """
    quoted_terms = [f'{field}:"{term}"' for term in terms]
    return " AND ".join(quoted_terms)


def search_arxiv(terms: list[str], max_results=5, category: str | None = None):
    client_arxiv = arxiv.Client()

    query = build_and_query(terms, field="all")
    if category:
        query = f"({query}) AND cat:{category}"

    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    return list(client_arxiv.results(search))


# ---------------------------------------------------------
# STAP 2a: Relevantiecheck met het taalmodel
# ---------------------------------------------------------

def is_relevant(topic: str, title: str, abstract: str) -> bool:
    prompt = f"""Onderwerp van het onderzoek: {topic}

Paper titel: {title}
Paper abstract: {abstract}

Is dit paper inhoudelijk relevant voor het onderzoeksonderwerp? Antwoord met exact
één woord: JA of NEE."""

    response = client.chat.completions.create(
        model="gpt-4o",
        max_tokens=5,
        messages=[{"role": "user", "content": prompt}]
    )
    answer = response.choices[0].message.content.strip().upper()
    return answer.startswith("JA")


# ---------------------------------------------------------
# STAP 2b: Samenvatten van een paper
# ---------------------------------------------------------

SYSTEM_PROMPT = """Je bent een academische onderzoeksassistent. Je krijgt de titel en het
abstract van een wetenschappelijk paper. Je taak:

1. Vat het paper samen in 2-3 zinnen, in het Engels, in je eigen woorden.
2. Lijst de belangrijkste bevindingen/bijdragen op als bullet points (max 4).

BELANGRIJKE REGELS:
- Gebruik UITSLUITEND informatie die letterlijk in het gegeven abstract staat.
- Verzin GEEN cijfers, resultaten, methodes of claims die niet expliciet vermeld worden.
- Als het abstract iets niet vermeldt (bv. exacte scores, dataset-namen), vermeld dat dan
  niet in je samenvatting — laat het gewoon weg in plaats van te gokken.
- Antwoord in dit exacte formaat:

SAMENVATTING: <2-3 zinnen>
KERNBEVINDINGEN:
- <bevinding 1>
- <bevinding 2>
- ...
"""

def summarize_paper(title: str, abstract: str) -> str:
    if not abstract:
        return "Geen abstract beschikbaar voor dit paper."

    user_prompt = f"Titel: {title}\n\nAbstract: {abstract}"

    response = client.chat.completions.create(
        model="gpt-4o",
        max_tokens=400,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ]
    )
    return response.choices[0].message.content

# ---------------------------------------------------------
# Stap 4: Hallucinatiecheck
# ---------------------------------------------------------

def check_hallucination(abstract: str, summary: str) -> str:
    prompt = f"""Hier is een origineel paper-abstract en een samenvatting die daarvan gemaakt werd.

ORIGINEEL ABSTRACT:
{abstract}

SAMENVATTING:
{summary}

Controleer grondig: bevat de samenvatting ENIGE claim, cijfer, resultaat of bewering die niet
letterlijk of duidelijk afgeleid kan worden uit het originele abstract? Let ook op subtiele
betekenisverschuivingen (bv. een eigenschap die aan het verkeerde onderdeel wordt toegeschreven).

Antwoord in dit formaat:
OORDEEL: <GEEN PROBLEMEN of PROBLEMEN GEVONDEN>
DETAILS: <leg uit welke claim problematisch is, of zeg 'n.v.t.' als er geen problemen zijn>"""

    response = client.chat.completions.create(
        model="gpt-4o",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def save_results(topic: str, results: list[dict], folder: str = "output"):
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nResultaten opgeslagen in: {filename}")
    return filename

# ---------------------------------------------------------
# Alles samen: retrieval -> relevantiecheck -> samenvatting
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = "large language models for scientific research"

    papers = search_arxiv(
        terms=["large language model", "scientific research"],
        max_results=2,
        category="cs.CL"
    )

    if not papers:
        print("Geen papers gevonden. Probeer je query of category aan te passen.")

    all_results = []

    for paper in papers:
        print("=" * 80)
        print("Titel:", paper.title)
        print("Categorieën:", paper.categories)

        relevant = is_relevant(topic, paper.title, paper.summary)
        print("Relevant volgens model:", "JA" if relevant else "NEE")

        result = {
            "title": paper.title,
            "arxiv_id": paper.entry_id,
            "categories": paper.categories,
            "published_year": paper.published.year,
            "authors": [a.name for a in paper.authors],
            "abstract": paper.summary,
            "relevant": relevant,
            "summary": None,
            "hallucination_check": None,
        }

        if not relevant:
            print("(Overgeslagen wegens niet-relevant)")
            all_results.append(result)
            continue

        print("\n=== ORIGINEEL ABSTRACT ===")
        print(paper.summary)

        print("\n=== SAMENVATTING VAN HET MODEL ===")
        summary = summarize_paper(paper.title, paper.summary)
        print(summary)

        print("\n=== HALLUCINATIE-CHECK ===")
        check = check_hallucination(paper.summary, summary)
        print(check)
        print()

        result["summary"] = summary
        result["hallucination_check"] = check
        all_results.append(result)

    save_results(topic, all_results)