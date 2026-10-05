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
const AGENT = "5850C7"; // markeert een stap waar een LLM-agent zelf redeneert/oordeelt/schrijft (uit docs/pipeline_architecture.html)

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
// Kleine horizontale staafdiagram-helper (plain, geen aparte chart-engine
// nodig) -- gebruikt voor de hypothese/beoordeling-uitkomsten, 2 naast elkaar
// op 1 slide waar een echte addChart té breed zou uitvallen.
// ===========================================================
function drawMiniBarChart(slide, rows, x, y, w, maxVal) {
  const rowH = 0.5, labelW = w * 0.42, barW = w - labelW - 0.55;
  rows.forEach((row, i) => {
    const [label, value, color] = row;
    const ry = y + i * rowH;
    slide.addText(label, { x, y: ry, w: labelW, h: rowH - 0.08, valign: "middle", fontFace: FONT, fontSize: 11.5, color: INK, isTextBox: true, margin: 0 });
    slide.addShape("roundRect", { x: x + labelW, y: ry + 0.09, w: barW, h: rowH - 0.26, rectRadius: 0.02, fill: { color: "EDEDED" }, line: { type: "none" } });
    const fillW = Math.max(barW * (value / maxVal), 0.05);
    slide.addShape("roundRect", { x: x + labelW, y: ry + 0.09, w: fillW, h: rowH - 0.26, rectRadius: 0.02, fill: { color }, line: { type: "none" } });
    slide.addText(String(value), { x: x + labelW + barW + 0.08, y: ry, w: 0.45, h: rowH - 0.08, valign: "middle", fontFace: FONT, fontSize: 11.5, bold: true, color: INK, isTextBox: true, margin: 0 });
  });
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
// Gedeeld: exacte pipeline-structuur, 1-op-1 overgenomen uit
// docs/pipeline_architecture.html (dezelfde stappen, dezelfde
// agent-stippen, dezelfde 3 lussen) -- ipv de vereenvoudigde
// 7-blokken-rij van hiervoor. objectName per doos is bewust
// identiek tussen de overzichtsslide en de 4 zoom-in-slides,
// zodat een manuele PowerPoint-Morph-overgang (Transitions > Morph
// op slides 6 t/m 10) de dozen zelf herkent en er vloeiend
// tussen kan animeren, ook al verandert hun grootte/positie.
// ===========================================================
const PIPE_BOXES = [
  { id: "topic", label: "Topic", sub: "human picks the topic", part: 0, agent: false, kind: "muted" },
  { id: "outline", label: "Outline", sub: "4-6 subtopics", part: 1, agent: true },
  { id: "search", label: "Search &\nverify papers", sub: "arXiv, checked for real relevance", part: 1, agent: true },
  { id: "openalex", label: "+ OpenAlex", sub: "adds peer-review status per paper", part: 1, agent: false },
  { id: "litchapter", label: "Literature\nchapter", sub: "Markdown, fully cited", part: 1, agent: true },

  { id: "programme", label: "Research\nprogramme", sub: "1..N hypotheses, one call", part: 2, agent: true, kind: "accent" },
  { id: "methodology", label: "Methodology", sub: "+ dataset justification", part: 2, agent: true },
  { id: "validation", label: "Validation", sub: "checked on 7 criteria", part: 2, agent: true },
  { id: "approved", label: "Approved\nspec", sub: "data handed off, not an agent", part: 2, agent: false },

  { id: "dataset", label: "Dataset\nresolution", sub: "Hugging Face, verified", part: 3, agent: false },
  { id: "codegen", label: "Code\ngeneration", sub: "GPT-4o", part: 3, agent: true },
  { id: "sandbox", label: "Sandbox\nexecution", sub: "Docker, isolated, unrestricted installs", part: 3, agent: false },
  { id: "interp", label: "Interpretation", sub: "fidelity + honest hypothesis verdict", part: 3, agent: true },

  { id: "thesis", label: "Thesis chapters", sub: "Intro → Conclusion, official UGent layout", part: 4, agent: true, kind: "accent" },
  { id: "grading", label: "Grading", sub: "vs. the verbatim official rubric", part: 4, agent: true, kind: "accent" },
];
const PIPE_BY_ID = Object.fromEntries(PIPE_BOXES.map(b => [b.id, b]));

function pipeBoxStyle(box, dim) {
  if (box.kind === "muted") return { fill: WHITE, line: GREY, text: GREY };
  if (box.kind === "accent" && !dim) return { fill: BLUE, line: BLUE, text: WHITE };
  if (dim) return { fill: WHITE, line: GREY, text: GREY };
  return { fill: SOFT_BLUE, line: BLUE, text: BLUE };
}

// Tekent 1 doos + optioneel agent-stip + (optioneel) subtekst. Coordinaten
// in inch, rechtstreeks meegegeven -- overzicht en zoom-slides gebruiken
// elk hun eigen lay-out, maar dezelfde objectName per doos-id.
function drawPipeBox(slide, box, x, y, w, h, opts = {}) {
  const { dim = false, fontSize = 9, showSub = false, subFontSize = 9.5 } = opts;
  const style = pipeBoxStyle(box, dim);
  slide.addShape("roundRect", {
    x, y, w, h, rectRadius: 0.05, fill: { color: style.fill }, line: { color: style.line, width: box.kind === "accent" && !dim ? 1.5 : 1 },
    objectName: box.id,
  });
  if (box.agent && !dim) {
    slide.addShape("ellipse", { x: x + w - 0.16, y: y + 0.06, w: 0.1, h: 0.1, fill: { color: AGENT }, line: { type: "none" }, objectName: box.id + "_dot" });
  }
  if (showSub) {
    slide.addText(box.label.replace(/\n/g, " "), {
      x: x + 0.1, y: y + 0.08, w: w - 0.2, h: h * 0.48, align: "left", valign: "bottom", fontFace: FONT, fontSize,
      color: style.text, bold: true, isTextBox: true, margin: 0, objectName: box.id + "_label",
    });
    slide.addText(box.sub, {
      x: x + 0.1, y: y + h * 0.58, w: w - 0.2, h: h * 0.38, align: "left", valign: "top", fontFace: FONT, fontSize: subFontSize,
      color: dim ? GREY : (box.kind === "accent" ? SOFT_BLUE : INK), isTextBox: true, margin: 0, objectName: box.id + "_sub",
    });
  } else {
    slide.addText(box.label, {
      x, y, w, h, align: "center", valign: "middle", fontFace: FONT, fontSize, color: style.text, bold: true,
      isTextBox: true, margin: 2, objectName: box.id + "_label",
    });
  }
}

function hArrow(slide, x1, y, x2, color = BLUE, width = 1) {
  slide.addShape("line", { x: Math.min(x1, x2), y, w: Math.abs(x2 - x1), h: 0.001, line: { color, width, endArrowType: "triangle" } });
}
function elbowDown(slide, x1, y1, x2, y2, color = INK, width = 1) {
  // van (x1,y1) recht omlaag tot y2, dan opzij naar x2, pijl aan het einde
  const midY = (y1 + y2) / 2;
  slide.addShape("line", { x: x1, y: y1, w: 0.001, h: midY - y1, line: { color, width } });
  slide.addShape("line", { x: Math.min(x1, x2), y: midY, w: Math.abs(x2 - x1), h: 0.001, line: { color, width } });
  slide.addShape("line", { x: x2, y: midY, w: 0.001, h: y2 - midY, line: { color, width, endArrowType: "triangle" } });
}
function loopArrow(slide, x, y, w, h, label, labelY, opts = {}) {
  // Expliciete U-vormige stippellijn (3 rechte segmenten) ipv een preset
  // connector-shape -- zo ligt de exacte geometrie vast en kan de lijn
  // nooit onvoorspelbaar door een ander label heen lopen.
  // Alle 3 segmenten met positieve w/h (nooit negatief -- een negatieve
  // extent op een line-shape wordt door pptxgenjs geaccepteerd maar door
  // echte PowerPoint geweigerd bij het openen, wat het hele bestand
  // onopenbaar maakt). De pijl wijst omhoog via flipV, niet via een
  // negatieve hoogte.
  const color = AMBER, width = 1.75;
  slide.addShape("line", { x: x + w, y, w: 0.001, h, line: { color, width, dashType: "dash" } });
  slide.addShape("line", { x, y: y + h, w, h: 0.001, line: { color, width, dashType: "dash" } });
  slide.addShape("line", { x, y, w: 0.001, h, flipV: true, line: { color, width, dashType: "dash", endArrowType: "triangle" } });
  const labelW = Math.max(w + 1.0, 3.2);
  const labelX = (x + w / 2) - labelW / 2;
  (Array.isArray(label) ? label : [label]).forEach((line, i) => {
    slide.addText(line, {
      x: labelX, y: labelY + i * 0.22, w: labelW, h: 0.22, align: "center", fontFace: FONT, fontSize: opts.fontSize || 10,
      italic: true, color: AMBER, isTextBox: true, margin: 0,
    });
  });
}

// ===========================================================
// 6 -- Architectuuroverzicht: de VOLLEDIGE, dichte versie (bewust
// veel blokken, weinig detailtekst) -- Dajo overloopt dit live en
// zoomt dan per onderdeel in op de volgende 4 slides.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Pipeline Architecture");
  sectionIcon(s, ICON_BOARD);

  const boundX = 1.5, boundY = 1.02, boundW = 11.15, boundH = 5.5;
  s.addShape("roundRect", { x: boundX, y: boundY, w: boundW, h: boundH, rectRadius: 0.12, fill: { type: "none" }, line: { color: GREY, width: 1, dashType: "dash" } });
  s.addText("AUTONOMOUS — NO HUMAN DURING EXECUTION", { x: boundX + 0.15, y: boundY - 0.22, w: boundW - 0.3, h: 0.2, fontFace: FONT, fontSize: 9, color: GREY, isTextBox: true, margin: 0 });

  const rowY = { topic: 1.1, r1: 1.1, r2: 2.0, r3: 3.35, r4: 5.05, r5: 5.8 };
  const boxH1 = 0.48, boxH4 = 0.58;

  // Topic (buiten de autonomie-grens)
  const topicX = 0.25, topicW = 1.1;
  drawPipeBox(s, PIPE_BY_ID.topic, topicX, rowY.topic, topicW, boxH1, { fontSize: 9 });

  // Rij 1 -- Literatuurstudie
  const row1 = [["outline", 1.55], ["search", 2.5], ["openalex", 2.35], ["litchapter", 1.9]];
  let cx = 1.7;
  const row1X = {};
  row1.forEach(([id, w], i) => {
    drawPipeBox(s, PIPE_BY_ID[id], cx, rowY.r1, w, boxH1, { fontSize: 9 });
    row1X[id] = { x: cx, w };
    if (i === 0) hArrow(s, topicX + topicW, rowY.topic + boxH1 / 2, cx, GREY);
    else { const [prevId] = row1[i - 1]; hArrow(s, row1X[prevId].x + row1X[prevId].w, rowY.r1 + boxH1 / 2, cx, BLUE); }
    cx += w + 0.18;
  });

  // Rij 2 -- Research design
  const row2 = [["programme", 1.95], ["methodology", 1.85], ["validation", 1.7], ["approved", 1.6]];
  cx = 1.95;
  const row2X = {};
  row2.forEach(([id, w], i) => {
    drawPipeBox(s, PIPE_BY_ID[id], cx, rowY.r2, w, boxH1, { fontSize: 9 });
    row2X[id] = { x: cx, w };
    if (i > 0) { const [prevId] = row2[i - 1]; hArrow(s, row2X[prevId].x + row2X[prevId].w, rowY.r2 + boxH1 / 2, cx, BLUE); }
    cx += w + 0.18;
  });
  // literatuurhoofdstuk -> research programme
  elbowDown(s, row1X.litchapter.x + row1X.litchapter.w / 2, rowY.r1 + boxH1, row2X.programme.x + row2X.programme.w / 2, rowY.r2, GREY);
  // design-revisielus: validation -> methodology
  loopArrow(s, row2X.methodology.x + row2X.methodology.w * 0.75, rowY.r2 + boxH1,
    (row2X.validation.x + row2X.validation.w / 2) - (row2X.methodology.x + row2X.methodology.w * 0.75), 0.45,
    "needs revision, max 2 rounds", rowY.r2 + boxH1 + 0.51, { fontSize: 9 });

  // Rij 3 -- Uitvoering
  const row3 = [["dataset", 1.9], ["codegen", 1.7], ["sandbox", 1.95], ["interp", 1.6]];
  cx = 1.95;
  const row3X = {};
  row3.forEach(([id, w], i) => {
    drawPipeBox(s, PIPE_BY_ID[id], cx, rowY.r3, w, boxH1, { fontSize: 9 });
    row3X[id] = { x: cx, w };
    if (i > 0) { const [prevId] = row3[i - 1]; hArrow(s, row3X[prevId].x + row3X[prevId].w, rowY.r3 + boxH1 / 2, cx, BLUE); }
    cx += w + 0.18;
  });
  // approved -> dataset resolution
  elbowDown(s, row2X.approved.x + row2X.approved.w / 2, rowY.r2 + boxH1, row3X.dataset.x + row3X.dataset.w / 2, rowY.r3, GREY);
  // binnenste lus: sandbox-fout -> code generation opnieuw (dicht bij de rechterrand van codegen, dus dicht bij sandbox)
  loopArrow(s, row3X.codegen.x + row3X.codegen.w * 0.88, rowY.r3 + boxH1,
    (row3X.sandbox.x + row3X.sandbox.w / 2) - (row3X.codegen.x + row3X.codegen.w * 0.88), 0.35,
    "execution error → retry, max 4×", rowY.r3 + boxH1 + 0.41, { fontSize: 8.5 });
  // buitenste lus: kwaliteitspoort niet gehaald -> code generation opnieuw (dicht bij de linkerrand van codegen,
  // ver van de binnenste lus, zodat de twee stippellijnen elkaars label niet doorkruisen)
  loopArrow(s, row3X.codegen.x + row3X.codegen.w * 0.12, rowY.r3 + boxH1,
    (row3X.interp.x + row3X.interp.w / 2) - (row3X.codegen.x + row3X.codegen.w * 0.12), 0.62,
    ["quality gate not met → retry, max 2 extra rounds", "never on a rejected hypothesis (anti p-hacking)"], rowY.r3 + boxH1 + 0.68, { fontSize: 8.5 });

  // Rij 4 -- Synthese
  const thesisX = 3.85, thesisW = 5.3;
  drawPipeBox(s, PIPE_BY_ID.thesis, thesisX, rowY.r4, thesisW, boxH4, { fontSize: 12 });
  elbowDown(s, row1X.litchapter.x + row1X.litchapter.w / 2, rowY.r1 + boxH1, thesisX + thesisW - 0.5, rowY.r4, GREY);
  elbowDown(s, row3X.interp.x + row3X.interp.w / 2, rowY.r3 + boxH1, thesisX + 0.9, rowY.r4, GREY);

  // Rij 5 -- Beoordeling
  const gradingX = 3.85, gradingW = 5.3;
  drawPipeBox(s, PIPE_BY_ID.grading, gradingX, rowY.r5, gradingW, boxH1, { fontSize: 12 });
  s.addShape("line", { x: thesisX + thesisW / 2, y: rowY.r4 + boxH4, w: 0.001, h: rowY.r5 - (rowY.r4 + boxH4), line: { color: BLUE, width: 1, endArrowType: "triangle" } });

  s.addText("● = LLM agent step (reasoning, judgment, or writing)", {
    x: boundX, y: boundY + boundH + 0.06, w: 6, h: 0.22, fontFace: FONT, fontSize: 9.5, italic: true, color: AGENT, isTextBox: true, margin: 0,
  });
  footer(s, 6);
}

// ===========================================================
// Pagenummering vanaf hier via teller ipv losse letters, zodat het
// invoegen van de 4 nieuwe pipeline-walkthrough-slides (7-10) niet
// elk volgend footer-nummer met de hand moet doen kloppen.
// ===========================================================
let pageNum = 6;
function nextPage() { return ++pageNum; }

// ===========================================================
// 7-10 -- Pipeline walkthrough: 4 zoom-in-slides, elk toont enkel de
// dozen van dat onderdeel, vergroot en met volledige subtekst -- de
// rest van slide 6's dichte diagram valt weg. objectName per doos is
// identiek aan slide 6, dus een manuele Morph-overgang (Transitions >
// Morph op slides 6 t/m 10) laat ze zelf naar hun nieuwe grootte en
// plaats bewegen; niet-overeenkomende dozen faden gewoon uit.
// ===========================================================
function pipelinePartSlide(partLabel, boxIds, loops, headline, bullets, calloutValue, calloutLabel) {
  const s = pres.addSlide();
  titleBar(s, partLabel);
  sectionIcon(s, ICON_BOARD);

  const n = boxIds.length;
  const rowY = 1.05, boxH = 1.15;
  const totalGap = 0.3 * (n - 1);
  const boxW = (11.5 - totalGap) / n;
  const boxX = {};
  let cx = 0.9;
  boxIds.forEach((id, i) => {
    drawPipeBox(s, PIPE_BY_ID[id], cx, rowY, boxW, boxH, { showSub: true, fontSize: 13, subFontSize: 10 });
    boxX[id] = cx;
    if (i > 0) hArrow(s, boxX[boxIds[i - 1]] + boxW, rowY + boxH / 2, cx, BLUE, 1.25);
    cx += boxW + 0.3;
  });

  let loopsBottom = rowY + boxH + 0.45;
  (loops || []).forEach(loop => {
    const fromX = boxX[loop.to] + boxW * loop.toFrac; // pijl komt uit "to" (bv. code generation) terug
    const toX = boxX[loop.from] + boxW * loop.fromFrac;
    const labelY = rowY + boxH + loop.h + 0.08;
    const nLines = Array.isArray(loop.label) ? loop.label.length : 1;
    loopArrow(s, fromX, rowY + boxH, toX - fromX, loop.h, loop.label, labelY, { fontSize: 11 });
    loopsBottom = Math.max(loopsBottom, labelY + nLines * 0.24 + 0.25);
  });

  const contentY = loopsBottom;
  s.addText(headline, {
    x: 0.9, y: contentY, w: 11.5, h: 0.5, fontFace: FONT, fontSize: 16, bold: true, color: INK, isTextBox: true, margin: 0,
  });
  const items = bullets.map((b, i) => ({
    text: b, options: { bullet: { code: "2022" }, color: INK, breakLine: i < bullets.length - 1, paraSpaceAfter: 10 },
  }));
  const bulletsY = contentY + 0.55;
  s.addText(items, {
    x: 0.9, y: bulletsY, w: calloutValue ? 7.9 : 11.5, h: 7.0 - bulletsY, fontFace: FONT, fontSize: 13.5, valign: "top", isTextBox: true, margin: 0,
  });
  if (calloutValue) {
    s.addShape("roundRect", { x: 9.3, y: bulletsY + 0.1, w: 3.1, h: 1.75, rectRadius: 0.08, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    s.addText(calloutValue, { x: 9.3, y: bulletsY + 0.3, w: 3.1, h: 0.85, align: "center", fontFace: FONT, fontSize: 24, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText(calloutLabel, { x: 9.45, y: bulletsY + 1.1, w: 2.8, h: 0.65, align: "center", fontFace: FONT, fontSize: 10.5, color: INK, isTextBox: true, margin: 0 });
  }
  footer(s, nextPage());
  return s;
}

// 7 -- Part 1: Literature study
pipelinePartSlide(
  "Part 1 — Literature Study",
  ["outline", "search", "openalex", "litchapter"],
  null,
  "Finds, reads, and verifies real sources before anything else is designed",
  [
    "One call outlines 4-6 subtopics, then searches arXiv and checks each result for real relevance",
    "OpenAlex adds each paper's peer-review status on top of the arXiv match",
    "Every citation is hallucination-checked against real records — not just \"looks plausible\"",
    "Result: a fully cited literature chapter that grounds the hypothesis in real prior work",
  ],
  "61/61",
  "citations arXiv-verified as real"
);

// 8 -- Part 2: Research design (research programme + design loop)
pipelinePartSlide(
  "Part 2 — Research Design",
  ["programme", "methodology", "validation", "approved"],
  [{ to: "methodology", toFrac: 0.75, from: "validation", fromFrac: 0.5, h: 0.55, label: "needs revision, max 2 rounds" }],
  "Turns a topic into a concrete, falsifiable, sandbox-runnable experiment plan",
  [
    "One call proposes an overarching question plus 1-N related sub-hypotheses (the model's own choice of N)",
    "Methodology adds dataset justification; Validation checks the design on 7 fixed criteria",
    "Not approved (e.g. not falsifiable, not feasible)? Automatic revision, up to 2 rounds",
    "Explicitly told an AI — not a human — will execute the code, so it must stay within sandbox limits",
  ],
  "74% → 95%",
  "designs approved within budget, after adding the retry loop"
);

// 9 -- Part 3: Execution (sandbox) & interpretation
pipelinePartSlide(
  "Part 3 — Execution & Interpretation",
  ["dataset", "codegen", "sandbox", "interp"],
  [
    { to: "codegen", toFrac: 0.88, from: "sandbox", fromFrac: 0.5, h: 0.4, label: "execution error → retry, max 4×" },
    { to: "codegen", toFrac: 0.12, from: "interp", fromFrac: 0.5, h: 0.85, label: ["quality gate not met → retry, max 2 extra rounds", "never on a rejected hypothesis (anti p-hacking)"] },
  ],
  "Generates real code, runs it in isolation, and judges its own results honestly",
  [
    "Resolves a real, verified Hugging Face dataset, then writes executable Python for the approved design",
    "Runs it in a resource-limited, isolated Docker sandbox — never on the host machine",
    "Interpretation reads the actual output: fidelity-to-spec, plus an honest hypothesis verdict",
    "Quality loop retries the SAME design on low fidelity — never redesigns to force a nicer result",
  ],
  "0% → 5%",
  "strict quality gate met — still the main open problem"
);

// 10 -- Part 4: Thesis writing, grading & final package
pipelinePartSlide(
  "Part 4 — Thesis, Grading & Package",
  ["thesis", "grading"],
  null,
  "Assembles every experiment into a real thesis, then grades itself",
  [
    "Writes every chapter (Introduction through Societal Reflection) plus abstract, from the literature and all interpreted results",
    "Produces a ready-to-compile UGent LaTeX project, not just plain text",
    "An independent grading pass scores it on the verbatim official rubric, then a second pass checks for leniency",
    "Final package bundles thesis + grading + LaTeX project — zero human involvement, start to finish",
  ],
  "$1.36",
  "avg. cost per complete, autonomously generated thesis"
);

// ===========================================================
// 11 -- Sectiemarker 2: Evaluation methodology & results
// ===========================================================
agendaSlide(1, nextPage());

// ===========================================================
// Resultatenoverzicht (2 slides), VOOR de A/B/G-uitleg: de 6 onderwerpen uit
// de 22 sep-batch, telkens topic + geteste hypothese(s) + verdict (slide 1),
// dan beoordeling + geschatte omvang (slide 2). Bron: het mechanische
// evaluatierapport in evaluation/pipeline_metrics/output/ -- exact dezelfde
// cijfers als het "Topics & Experiments Tested"-tabel verderop, maar nu per
// hypothese (niet enkel de laatste kwaliteitsronde) en met de beoordeling
// erbij. Bewust plain tables, geen extra opsmuk.
// ===========================================================
const RESULTS_ROWS = [
  {
    topic: "Image classification\n(microcontrollers)",
    hyps: [
      ["Network slimming (L1-reg on batch-norm) cuts CNN size without accuracy loss", "Inconclusive"],
      ["Mixed-precision/INT8 quantization improves memory & energy, no accuracy loss", "Confirmed"],
    ],
    grading: { good: 7, suff: 7, insuff: 2, excellent: 0 },
    pages: 21,
  },
  {
    topic: "Keyword spotting\n(microcontrollers)",
    hyps: [
      ["INT8 quantization cuts model size/energy without hurting accuracy", "Confirmed"],
      ["Prototypical networks/metric learning improve accuracy in low-data settings", "Confirmed"],
    ],
    grading: { good: 5, suff: 9, insuff: 2, excellent: 0 },
    pages: 20,
  },
  {
    topic: "Object detection\n(edge GPUs)",
    hyps: [
      ["Elastic kernels + lightweight heads cut latency, <5% accuracy loss", "Inconclusive"],
    ],
    grading: { good: 8, suff: 3, insuff: 5, excellent: 0 },
    pages: 17,
  },
  {
    topic: "Semantic segmentation\n(mobile)",
    hyps: [
      ["Ghost modules improve efficiency, keep accuracy vs. MobileNetV3", "Inconclusive"],
      ["Memory-traffic optimization (HarDNet-style) cuts latency ≥30%", "Confirmed"],
    ],
    grading: { good: 3, suff: 9, insuff: 3, excellent: 1 },
    pages: 20,
  },
  {
    topic: "Text classification\n(edge accelerators)",
    hyps: [
      ["NAS + lightweight design + quantization jointly improve speed & accuracy", "Inconclusive"],
    ],
    grading: { good: 8, suff: 5, insuff: 1, excellent: 2 },
    pages: 19,
  },
  {
    topic: "Anomaly detection\n(IoT sensor nodes)",
    hyps: [
      ["TCNs outperform traditional methods via long-range temporal dependencies", "Confirmed"],
      ["GNNs improve detection by modeling inter-sensor relationships", "Inconclusive"],
    ],
    grading: { good: 5, suff: 6, insuff: 5, excellent: 0 },
    pages: 23,
  },
];
const VERDICT_COLOR = { Confirmed: GOOD, Inconclusive: AMBER, Rejected: CORAL };

// -- Slide: topic + hypothese(s) + verdict --
{
  const s = pres.addSlide();
  titleBar(s, "Results — What We Actually Tested");
  sectionIcon(s, ICON_WALL);
  s.addText("The 22 Sep batch: 6 topics, evaluated in one go.", {
    x: 0.6, y: 1.1, w: 12.1, h: 0.35, italic: true, fontFace: FONT, fontSize: 12.5, color: GREY, isTextBox: true, margin: 0,
  });
  const colW = [2.1, 8.2, 1.85], x0 = 0.6, y0 = 1.45, rowH = 0.8;
  let cx = x0;
  const colX = colW.map(w => { const v = cx; cx += w; return v; });
  const header = ["Topic", "Hypothesis tested", "Verdict"];
  header.forEach((h, c) => {
    s.addText(h, { x: colX[c] + 0.1, y: y0, w: colW[c] - 0.15, h: 0.32, fontFace: FONT, fontSize: 12, bold: true, color: WHITE, valign: "middle", isTextBox: true, margin: 0 });
  });
  s.addShape("rect", { x: x0, y: y0, w: colW.reduce((a, b) => a + b, 0), h: 0.32, fill: { color: BLUE }, line: { type: "none" } });
  RESULTS_ROWS.forEach((row, r) => {
    const y = y0 + 0.32 + r * rowH;
    if (r % 2 === 0) s.addShape("rect", { x: x0, y, w: colW.reduce((a, b) => a + b, 0), h: rowH, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    s.addText(row.topic, { x: colX[0] + 0.1, y, w: colW[0] - 0.15, h: rowH, valign: "middle", fontFace: FONT, fontSize: 11, bold: true, color: INK, isTextBox: true, margin: 0 });
    const hypLines = row.hyps.map((h, i) => ({
      text: h[0], options: { color: INK, breakLine: i < row.hyps.length - 1, paraSpaceAfter: 4 },
    }));
    s.addText(hypLines, { x: colX[1] + 0.1, y, w: colW[1] - 0.2, h: rowH, valign: "middle", fontFace: FONT, fontSize: 10.5, isTextBox: true, margin: 0 });
    const verdictLines = row.hyps.map((h, i) => ({
      text: h[1], options: { color: VERDICT_COLOR[h[1]] || INK, bold: true, breakLine: i < row.hyps.length - 1, paraSpaceAfter: 4 },
    }));
    s.addText(verdictLines, { x: colX[2] + 0.1, y, w: colW[2] - 0.15, h: rowH, valign: "middle", fontFace: FONT, fontSize: 10.5, isTextBox: true, margin: 0 });
  });
  footer(s, nextPage());
}

// -- Slide: grading + geschatte omvang --
{
  const s = pres.addSlide();
  titleBar(s, "Results — Grading & Output Size");
  sectionIcon(s, ICON_WALL);
  s.addText("Same 6 topics — how the final, graded thesis document scored (16 applicable UGent criteria each).", {
    x: 0.6, y: 1.1, w: 12.1, h: 0.35, italic: true, fontFace: FONT, fontSize: 12.5, color: GREY, isTextBox: true, margin: 0,
  });
  const colW2 = [2.6, 7.8, 1.75], x0b = 0.6, y0b = 1.55, rowH2 = 0.72;
  let cxb = x0b;
  const colX2 = colW2.map(w => { const v = cxb; cxb += w; return v; });
  const header2 = ["Topic", "Grading (16 criteria)", "Est. pages"];
  header2.forEach((h, c) => {
    s.addText(h, { x: colX2[c] + 0.1, y: y0b, w: colW2[c] - 0.15, h: 0.32, fontFace: FONT, fontSize: 12, bold: true, color: WHITE, valign: "middle", isTextBox: true, margin: 0 });
  });
  s.addShape("rect", { x: x0b, y: y0b, w: colW2.reduce((a, b) => a + b, 0), h: 0.32, fill: { color: BLUE }, line: { type: "none" } });
  RESULTS_ROWS.forEach((row, r) => {
    const y = y0b + 0.32 + r * rowH2;
    if (r % 2 === 0) s.addShape("rect", { x: x0b, y, w: colW2.reduce((a, b) => a + b, 0), h: rowH2, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    s.addText(row.topic.replace("\n", " "), { x: colX2[0] + 0.1, y, w: colW2[0] - 0.15, h: rowH2, valign: "middle", fontFace: FONT, fontSize: 10.5, bold: true, color: INK, isTextBox: true, margin: 0 });
    const g = row.grading;
    const parts = [];
    if (g.excellent) parts.push(`${g.excellent} Excellent`);
    parts.push(`${g.good} Good/V.Good`);
    parts.push(`${g.suff} Sufficient`);
    parts.push(`${g.insuff} Insufficient`);
    s.addText(parts.join("   ·   "), { x: colX2[1] + 0.1, y, w: colW2[1] - 0.2, h: rowH2, valign: "middle", fontFace: FONT, fontSize: 10.5, color: INK, isTextBox: true, margin: 0 });
    s.addText(`~${row.pages}`, { x: colX2[2] + 0.1, y, w: colW2[2] - 0.15, h: rowH2, valign: "middle", align: "center", fontFace: FONT, fontSize: 12, bold: true, color: BLUE, isTextBox: true, margin: 0 });
  });
  s.addText("Page counts are word-count estimates (~350 words/page) — no LaTeX compiler was available to render exact page counts here.", {
    x: 0.6, y: y0b + 0.32 + RESULTS_ROWS.length * rowH2 + 0.15, w: 12.1, h: 0.35, italic: true, fontFace: FONT, fontSize: 10, color: GREY, isTextBox: true, margin: 0,
  });
  footer(s, nextPage());
}

// ===========================================================
// Referentie-onderwerp voor doorheen de hele presentatie -- keyword spotting
// (het enige van de 6 topics zonder enige mislukking: beide hypotheses
// bevestigd). Plain, informatief, geen extra opsmuk.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Reference Example — Keyword Spotting");
  sectionIcon(s, ICON_WALL);
  s.addText("Neural architecture design for keyword spotting on battery-powered microcontrollers", {
    x: 0.6, y: 1.1, w: 12.1, h: 0.35, bold: true, fontFace: FONT, fontSize: 14, color: BLUE, isTextBox: true, margin: 0,
  });
  s.addText("“Hey Siri”-style always-on trigger-word detection, running on a tiny battery-powered chip — must be both accurate and extremely resource-efficient.", {
    x: 0.6, y: 1.45, w: 12.1, h: 0.4, italic: true, fontFace: FONT, fontSize: 12, color: GREY, isTextBox: true, margin: 0,
  });

  // Linkerkolom: literatuur-subtopics
  const litX = 0.6, litY = 2.05, litW = 4.6;
  s.addText("LITERATURE — 6 SUBTOPICS", { x: litX, y: litY, w: litW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: INK, isTextBox: true, margin: 0 });
  const litTopics = [
    "Lightweight Neural Networks for Microcontrollers",
    "Keyword Spotting Algorithms for Edge Devices",
    "Quantization Techniques for Model Optimization",
    "Energy Consumption in Neural Processing",
    "Real-Time Inference on Constrained Hardware",
    "Transfer Learning for Keyword Spotting",
  ];
  s.addText(litTopics.map((t, i) => ({ text: t, options: { bullet: { code: "2022" }, color: INK, breakLine: i < litTopics.length - 1, paraSpaceAfter: 8 } })), {
    x: litX, y: litY + 0.35, w: litW, h: 3.3, fontFace: FONT, fontSize: 12.5, valign: "top", isTextBox: true, margin: 0,
  });

  // Rechterkolom: hypotheses + verdict
  const hypX = 5.55, hypY = 2.05, hypW = 7.2;
  s.addText("2 HYPOTHESES (BOTH CONFIRMED)", { x: hypX, y: hypY, w: hypW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: INK, isTextBox: true, margin: 0 });
  const hyps = [
    { t: "H1 — Compression angle", d: "INT8 quantization significantly reduces model size and energy consumption, without sacrificing accuracy.", src: "Garai & Samui (2025): similar compression cut model size by 69% with preserved performance." },
    { t: "H2 — Learning angle", d: "Transfer learning (prototypical networks, metric learning) improves accuracy in multilingual / limited-data scenarios.", src: "Seth, Kumar & Srivastava (2019): transfer learning helps keyword spotting under limited data." },
  ];
  const hypRowH = 1.55;
  hyps.forEach((h, i) => {
    const y = hypY + 0.4 + i * (hypRowH + 0.15);
    s.addShape("roundRect", { x: hypX, y, w: hypW, h: hypRowH, rectRadius: 0.06, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    s.addText(h.t, { x: hypX + 0.25, y: y + 0.12, w: hypW - 1.6, h: 0.3, fontFace: FONT, fontSize: 12.5, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText("✓ Confirmed", { x: hypX + hypW - 1.5, y: y + 0.12, w: 1.3, h: 0.3, align: "right", fontFace: FONT, fontSize: 12, bold: true, color: GOOD, isTextBox: true, margin: 0 });
    s.addText(h.d, { x: hypX + 0.25, y: y + 0.48, w: hypW - 0.5, h: 0.55, fontFace: FONT, fontSize: 12, color: INK, isTextBox: true, margin: 0 });
    s.addText(h.src, { x: hypX + 0.25, y: y + 1.08, w: hypW - 0.5, h: 0.4, italic: true, fontFace: FONT, fontSize: 10.5, color: GREY, isTextBox: true, margin: 0 });
  });

  // Onderaan: grading
  const gY = 6.15;
  s.addShape("line", { x: 0.6, y: gY, w: 12.1, h: 0.001, line: { color: SOFT_BLUE, width: 1 } });
  s.addText("Grading — 16 applicable criteria:", { x: 0.6, y: gY + 0.12, w: 3.3, h: 0.4, bold: true, fontFace: FONT, fontSize: 12.5, color: INK, valign: "middle", isTextBox: true, margin: 0 });
  s.addText("5 Good or Very Good   ·   9 Sufficient   ·   2 Insufficient", { x: 3.9, y: gY + 0.12, w: 8.8, h: 0.4, fontFace: FONT, fontSize: 12.5, color: INK, valign: "middle", isTextBox: true, margin: 0 });

  footer(s, nextPage());
}

// ===========================================================
// Tweede referentie-onderwerp -- object detection, WAAR HET FOUT GING.
// Zelfde opzet als de keyword-spotting-slide, maar nu bewust de mislukking
// tonen: 1 hypothese, niet aangetoond, met de concrete, eerlijke reden.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Reference Example — Object Detection");
  sectionIcon(s, ICON_WALL);
  s.addText("Neural architecture design for low-latency object detection on edge GPUs", {
    x: 0.6, y: 1.1, w: 12.1, h: 0.35, bold: true, fontFace: FONT, fontSize: 14, color: BLUE, isTextBox: true, margin: 0,
  });
  s.addText("Also the topic used for the naive-baseline comparison (Item B) — same run, same day.", {
    x: 0.6, y: 1.45, w: 12.1, h: 0.4, italic: true, fontFace: FONT, fontSize: 12, color: GREY, isTextBox: true, margin: 0,
  });

  // Linkerkolom: literatuur-subtopics
  const litX = 0.6, litY = 2.05, litW = 4.6;
  s.addText("LITERATURE — 5 SUBTOPICS", { x: litX, y: litY, w: litW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: INK, isTextBox: true, margin: 0 });
  const litTopics2 = [
    "Edge GPU Constraints and Optimization",
    "Efficient Backbone Networks",
    "Lightweight Detection Heads",
    "Quantization and Pruning Techniques",
    "Real-Time Performance Evaluation",
  ];
  s.addText(litTopics2.map((t, i) => ({ text: t, options: { bullet: { code: "2022" }, color: INK, breakLine: i < litTopics2.length - 1, paraSpaceAfter: 8 } })), {
    x: litX, y: litY + 0.35, w: litW, h: 3.3, fontFace: FONT, fontSize: 12.5, valign: "top", isTextBox: true, margin: 0,
  });

  // Rechterkolom: de ene hypothese -- gedeeltelijk bevestigd (het BESTE van
  // 3 uitvoeringsrondes, gekozen door de best-round-fallback -- de laatste
  // ronde liep zelf vast op NaN, maar werd daarom terecht verworpen).
  const hypX = 5.55, hypY = 2.05, hypW = 7.2;
  s.addText("1 HYPOTHESIS — PARTIALLY CONFIRMED", { x: hypX, y: hypY, w: hypW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: INK, isTextBox: true, margin: 0 });
  const hBoxY = hypY + 0.4;
  s.addShape("roundRect", { x: hypX, y: hBoxY, w: hypW, h: 1.55, rectRadius: 0.06, fill: { color: SOFT_BLUE }, line: { type: "none" } });
  s.addText("Elastic kernels + HGCNets + lightweight heads", { x: hypX + 0.25, y: hBoxY + 0.12, w: hypW - 2.3, h: 0.3, fontFace: FONT, fontSize: 12.5, bold: true, color: BLUE, isTextBox: true, margin: 0 });
  s.addText("~ Partially confirmed", { x: hypX + hypW - 2.2, y: hBoxY + 0.12, w: 1.95, h: 0.3, align: "right", fontFace: FONT, fontSize: 12, bold: true, color: AMBER, isTextBox: true, margin: 0 });
  s.addText("Latency: 0.0352s → 0.0200s (well beyond target). Accuracy: 74.8% → 80.1% — higher than baseline, not the “within 5% loss” the hypothesis expected.", { x: hypX + 0.25, y: hBoxY + 0.48, w: hypW - 0.5, h: 0.55, fontFace: FONT, fontSize: 12, color: INK, isTextBox: true, margin: 0 });
  s.addText("Grounded in 3 real cited papers (Zhao et al. 2023, Chenglin et al. 2024, Xie et al. 2019).", { x: hypX + 0.25, y: hBoxY + 1.08, w: hypW - 0.5, h: 0.4, italic: true, fontFace: FONT, fontSize: 10.5, color: GREY, isTextBox: true, margin: 0 });

  s.addText("WHY ONLY PARTIAL", { x: hypX, y: hBoxY + 1.85, w: hypW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  s.addText([
    { text: "Sandbox had no PyTorch/TensorFlow/CUDA at the time — both models were mock implementations on synthetic data, not real frameworks", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 8 } },
    { text: "A later retry of this same experiment fully broke (NaN on both metrics) — the pipeline's best-round fallback correctly discarded that worse attempt and kept this one instead", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 8 } },
    { text: "Fixed since: real DL frameworks are now pre-installed in the sandbox", options: { bullet: true, color: BLUE, italic: true } },
  ], { x: hypX, y: hBoxY + 2.15, w: hypW, h: 1.5, fontFace: FONT, fontSize: 12, valign: "top", isTextBox: true, margin: 0 });

  // Onderaan: grading
  const gY2 = 6.15;
  s.addShape("line", { x: 0.6, y: gY2, w: 12.1, h: 0.001, line: { color: SOFT_BLUE, width: 1 } });
  s.addText("Grading — 16 applicable criteria:", { x: 0.6, y: gY2 + 0.12, w: 3.3, h: 0.4, bold: true, fontFace: FONT, fontSize: 12.5, color: INK, valign: "middle", isTextBox: true, margin: 0 });
  s.addText("8 Good or Very Good   ·   3 Sufficient   ·   5 Insufficient", { x: 3.9, y: gY2 + 0.12, w: 8.8, h: 0.4, fontFace: FONT, fontSize: 12.5, color: INK, valign: "middle", isTextBox: true, margin: 0 });

  footer(s, nextPage());
}

// ===========================================================
// Derde referentie-onderwerp -- data augmentation, een run met echte,
// volledige mislukkingen op meerdere niveaus (literatuur EN 1 van de 2
// experimenten), zelf live gevolgd deze sessie -- geen risico op het
// best-round-fallback-rapportageprobleem hierboven, want hier was er
// gewoon geen betere ronde om naar terug te vallen.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Reference Example — Full Failure");
  sectionIcon(s, ICON_WALL);
  s.addText("Data augmentation strategies for improving neural network generalization on image classification with limited training data", {
    x: 0.6, y: 1.1, w: 12.1, h: 0.35, bold: true, fontFace: FONT, fontSize: 13, color: BLUE, isTextBox: true, margin: 0,
  });
  s.addText("Run the night before this presentation — failures at multiple, independent levels, stacked in one run.", {
    x: 0.6, y: 1.45, w: 12.1, h: 0.4, italic: true, fontFace: FONT, fontSize: 12, color: GREY, isTextBox: true, margin: 0,
  });

  // Linkerkolom: literatuur -- volledig mislukt
  const litX = 0.6, litY = 2.0, litW = 4.6;
  s.addText("LITERATURE — FAILED ENTIRELY", { x: litX, y: litY, w: litW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  const litTopics3 = [
    "Overview of Data Augmentation Techniques",
    "Geometric Transformations for Image Augmentation",
    "Color and Intensity-Based Augmentation Methods",
    "Adversarial Example Based Augmentation",
    "Generative Adversarial Networks for Data Augmentation",
    "Evaluating Augmentation Impact on Generalization",
  ];
  s.addText(litTopics3.map((t, i) => ({ text: t, options: { bullet: { code: "2022" }, color: GREY, breakLine: i < litTopics3.length - 1, paraSpaceAfter: 6 } })), {
    x: litX, y: litY + 0.35, w: litW, h: 2.4, fontFace: FONT, fontSize: 11.5, valign: "top", isTextBox: true, margin: 0,
  });
  s.addText("6 planned subtopics — none searched. arXiv's own API returned HTTP 406 (external outage, not a pipeline bug). No citations, hypotheses not literature-grounded.", {
    x: litX, y: litY + 3.0, w: litW, h: 1.0, italic: true, fontFace: FONT, fontSize: 11, color: CORAL, valign: "top", isTextBox: true, margin: 0,
  });

  // Rechterkolom: 2 hypotheses, allebei zonder bruikbaar resultaat
  const hypX = 5.55, hypY = 2.0, hypW = 7.2, hRowH = 1.75;
  s.addText("2 HYPOTHESES — NEITHER SUCCEEDED", { x: hypX, y: hypY, w: hypW, h: 0.3, fontFace: FONT, fontSize: 12, bold: true, color: INK, isTextBox: true, margin: 0 });

  const y1 = hypY + 0.4;
  s.addShape("roundRect", { x: hypX, y: y1, w: hypW, h: hRowH, rectRadius: 0.06, fill: { color: "FBEAEA" }, line: { type: "none" } });
  s.addText("H1 — Traditional augmentation", { x: hypX + 0.25, y: y1 + 0.12, w: hypW - 2.0, h: 0.3, fontFace: FONT, fontSize: 12.5, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  s.addText("✗ Rejected", { x: hypX + hypW - 1.7, y: y1 + 0.12, w: 1.45, h: 0.3, align: "right", fontFace: FONT, fontSize: 12, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  s.addText("Rotation/flip/crop improves generalization with limited data.", { x: hypX + 0.25, y: y1 + 0.48, w: hypW - 0.5, h: 0.35, fontFace: FONT, fontSize: 11.5, color: INK, isTextBox: true, margin: 0 });
  s.addText("Did execute, but augmented accuracy (7.69%) was LOWER than baseline (9.36%) — the opposite of the hypothesis. Fidelity partial: augmentation steps ended up skipped, t-test returned NaN.", { x: hypX + 0.25, y: y1 + 0.85, w: hypW - 0.5, h: 0.8, fontFace: FONT, fontSize: 11, color: INK, valign: "top", isTextBox: true, margin: 0 });

  const y2 = y1 + hRowH + 0.15;
  s.addShape("roundRect", { x: hypX, y: y2, w: hypW, h: hRowH, rectRadius: 0.06, fill: { color: "FBEAEA" }, line: { type: "none" } });
  s.addText("H2 — GAN-based augmentation", { x: hypX + 0.25, y: y2 + 0.12, w: hypW - 2.3, h: 0.3, fontFace: FONT, fontSize: 12.5, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  s.addText("✗ Never executed", { x: hypX + hypW - 2.0, y: y2 + 0.12, w: 1.75, h: 0.3, align: "right", fontFace: FONT, fontSize: 12, bold: true, color: CORAL, isTextBox: true, margin: 0 });
  s.addText("GANs generate synthetic training examples that improve generalization beyond traditional augmentation.", { x: hypX + 0.25, y: y2 + 0.48, w: hypW - 0.5, h: 0.35, fontFace: FONT, fontSize: 11.5, color: INK, isTextBox: true, margin: 0 });
  s.addText("Zero result: round 1 timed out on a slow dataset download (4/4 attempts), round 2 crashed immediately on a ModuleNotFoundError. No best-round fallback possible — nothing to fall back to.", { x: hypX + 0.25, y: y2 + 0.85, w: hypW - 0.5, h: 0.8, fontFace: FONT, fontSize: 11, color: INK, valign: "top", isTextBox: true, margin: 0 });

  // Onderaan: grading
  const gY3 = 6.15;
  s.addShape("line", { x: 0.6, y: gY3, w: 12.1, h: 0.001, line: { color: SOFT_BLUE, width: 1 } });
  s.addText("Grading — 16 applicable criteria:", { x: 0.6, y: gY3 + 0.12, w: 3.3, h: 0.4, bold: true, fontFace: FONT, fontSize: 12.5, color: INK, valign: "middle", isTextBox: true, margin: 0 });
  s.addText("2 Good or Very Good   ·   6 Sufficient   ·   8 Insufficient", { x: 3.9, y: gY3 + 0.12, w: 8.8, h: 0.4, fontFace: FONT, fontSize: 12.5, color: INK, valign: "middle", isTextBox: true, margin: 0 });

  footer(s, nextPage());
}

// ===========================================================
// 8 -- Waarom empirisch evalueren (A+B+G) -- horizontale tijdlijn met
// medaillons ipv 3 identieke kaarten (dat kaartjes-patroon is precies wat
// als "AI-gegenereerd" aanvoelde op donderdag).
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Why Evaluate Empirically?");
  sectionIcon(s, ICON_WALL);
  const items = [
    { g: "A", q: "Does the process work as designed?", d: "process metrics, logged mechanically" },
    { g: "B", q: "Does it produce something a trivial prompt can't?", d: "same topic, naive prompt vs. pipeline" },
    { g: "G", q: "Is it practical to actually use?", d: "real cost, in dollars, per thesis" },
  ];
  const lineY = 3.35, x0 = 1.6, x1 = 11.7, dR = 0.55, textW = 3.6;
  const clampX = cx => Math.min(Math.max(cx - textW / 2, 0.4), 13.33 - 0.4 - textW);
  s.addShape("line", { x: x0 + dR, y: lineY, w: (x1 - x0 - 2 * dR), h: 0.001, line: { color: SOFT_BLUE, width: 3 } });
  items.forEach((it, i) => {
    const cx = x0 + (x1 - x0) * (i / (items.length - 1));
    const tx = clampX(cx);
    s.addShape("ellipse", { x: cx - dR, y: lineY - dR, w: dR * 2, h: dR * 2, fill: { color: BLUE }, line: { color: WHITE, width: 3 } });
    s.addText(it.g, { x: cx - dR, y: lineY - dR, w: dR * 2, h: dR * 2, align: "center", valign: "middle", fontFace: FONT, fontSize: 28, bold: true, color: WHITE, isTextBox: true, margin: 0 });
    const above = i % 2 === 0;
    s.addText(it.q, {
      x: tx, y: above ? lineY - dR - 1.5 : lineY + dR + 0.25, w: textW, h: 1.1,
      align: "center", valign: above ? "bottom" : "top", fontFace: FONT, fontSize: 15.5, bold: true, color: INK, isTextBox: true, margin: 0,
    });
    s.addText(it.d, {
      x: tx, y: above ? lineY - dR - 0.42 : lineY + dR + 1.15, w: textW, h: 0.4,
      align: "center", fontFace: FONT, fontSize: 11.5, italic: true, color: GREY, isTextBox: true, margin: 0,
    });
  });
  s.addText("Each alone is arguable. Together: it works (A), on something trivial prompting can't match (B), affordably (G).", {
    x: 0.9, y: 6.35, w: 11.5, h: 0.6, align: "center", italic: true, fontFace: FONT, fontSize: 14, color: BLUE, isTextBox: true, margin: 0,
  });
  footer(s, nextPage());
}

// ===========================================================
// 9 -- Item A: kerncijfers + een echt voorbeeld ernaast (niet los
// toegevoegd: het bewijst letterlijk wat de linkerkolom beweert). Stats
// als lopende lijst ipv 4 identieke kaarten, om diezelfde reden als hierboven.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Item A — Process Metrics");
  sectionIcon(s, ICON_WALL);
  const stats = [
    { v: "92%", l: "Success rate across 13 complete runs" },
    { v: "21 min", l: "Avg. run time, start to graded thesis" },
    { v: "74% → 95%", l: "Design loop: designs approved within budget" },
    { v: "0% → 5%", l: "Quality loop: strict gate rarely met (open problem)" },
  ];
  const x0 = 0.7, y0 = 1.55, rowH = 1.12, colW = 6.6;
  stats.forEach((st, i) => {
    const y = y0 + i * rowH;
    if (i > 0) s.addShape("line", { x: x0, y, w: colW, h: 0.001, line: { color: SOFT_BLUE, width: 1 } });
    s.addText(st.v, { x: x0, y: y + 0.12, w: 2.3, h: 0.85, valign: "middle", fontFace: FONT, fontSize: 26, bold: true, color: BLUE, isTextBox: true, margin: 0 });
    s.addText(st.l, { x: x0 + 2.4, y: y + 0.12, w: colW - 2.4, h: 0.85, valign: "middle", fontFace: FONT, fontSize: 13, color: INK, isTextBox: true, margin: 0 });
  });

  // Echt voorbeeld: 1 interpretatie-resultaat, letterlijk uit de logs (25/09, tekstclassificatie-run)
  const exX = 7.7, exY = 1.55, exW = 5.0;
  s.addShape("roundRect", { x: exX, y: exY, w: exW, h: 4.55, rectRadius: 0.08, fill: { color: SOFT_BLUE }, line: { type: "none" } });
  s.addText("REAL EXAMPLE — ONE INTERPRETATION RESULT", { x: exX + 0.3, y: exY + 0.25, w: exW - 0.6, h: 0.3, fontFace: FONT, fontSize: 11, bold: true, color: BLUE, isTextBox: true, margin: 0 });
  s.addText("Topic: NAS for text classification on edge accelerators", { x: exX + 0.3, y: exY + 0.6, w: exW - 0.6, h: 0.35, italic: true, fontFace: FONT, fontSize: 11.5, color: INK, isTextBox: true, margin: 0 });
  s.addText([
    { text: "Verdict: partially confirmed", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 6 } },
    { text: "DDNAS reached 98.8% accuracy vs. 65.4% for traditional NAS (p = 4.0×10⁻¹⁷)", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 6 } },
    { text: "...but used more power and had higher latency — the hypothesis is only half right, and it says so", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 6 } },
    { text: "Fidelity: partial — flags itself that deployment was simulated, not real hardware", options: { bullet: true, color: INK } },
  ], { x: exX + 0.3, y: exY + 1.05, w: exW - 0.6, h: 3.1, fontFace: FONT, fontSize: 12, valign: "top", isTextBox: true, margin: 0 });
  s.addText("— verbatim from interpretation/output/, 2026-09-25 run", { x: exX + 0.3, y: exY + 4.55 - 0.42, w: exW - 0.6, h: 0.3, italic: true, fontFace: FONT, fontSize: 10, color: GREY, isTextBox: true, margin: 0 });

  footer(s, nextPage());
}

// ===========================================================
// 10 -- Item A chart: zelfcorrectie-lus -- ENKEL de design loop (kwaliteitslus
// heeft nu haar eigen slide verderop, samen met de uitleg waarom die zo
// weinig gehaald wordt -- die twee horen inhoudelijk niet in dezelfde grafiek).
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Does the Self-Correction Loop Help?");
  sectionIcon(s, ICON_WALL);
  s.addChart("bar", [
    { name: "Design loop", labels: ["First attempt", "Eventual"], values: [74, 95] },
  ], {
    x: 0.7, y: 1.85, w: 7.0, h: 4.3, barDir: "col", barGapWidthPct: 40,
    showTitle: false, showLegend: false,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 13, dataLabelFormatCode: '0"%"',
    catAxisLabelColor: INK, catAxisLabelFontSize: 14, showValAxis: false, valAxisMaxVal: 110,
    valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [BLUE], dataBorder: { pt: 0 },
  });
  s.addText([
    { text: "Design loop (experiment design + validation)", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "74% approved on the first attempt → 95% eventually, within budget (max 2 revision rounds)", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "+21 percentage points from revision — the loop clearly rescues designs that would otherwise be rejected", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Revision never touches an already-rejected hypothesis — only an unapproved design gets reworked (anti p-hacking)", options: { bullet: true, color: INK } },
  ], { x: 8.1, y: 2.0, w: 4.6, h: 4.2, fontFace: FONT, fontSize: 13.5, valign: "top", isTextBox: true, margin: 0 });
  footer(s, nextPage());
}

// ===========================================================
// NIEUW -- tijd per pipeline-onderdeel (zelfde stijl/volgorde als de
// kostengrafiek bij Item G, maar dan tijd i.p.v. dollars). Bron: hetzelfde
// mechanische rapport (evaluation/pipeline_metrics/), 6 geinstrumenteerde
// runs, in echte pipeline-uitvoeringsvolgorde.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Where Does the Time Go?");
  sectionIcon(s, ICON_WALL);
  const stages = [
    ["Literature — outline", 29.5], ["Literature — relevance check", 110.3],
    ["Literature — extraction", 1171.1], ["Literature — hallucination check", 1352.5],
    ["Literature — publication status", 76.8], ["Literature — chapter writing", 233.2],
    ["Research programme", 34.4], ["Experiment design", 182.4],
    ["Dataset resolution", 118.7], ["Code generation", 526.7],
    ["Interpretation", 181.8], ["Thesis writing", 455.5], ["Grading", 262.9],
  ];
  s.addChart("bar", [{ name: "Time (min, total across 6 runs)", labels: stages.map(r => r[0]), values: stages.map(r => Math.round(r[1] / 6) / 10) }], {
    x: 0.5, y: 1.35, w: 8.2, h: 5.55, barDir: "bar", barGapWidthPct: 35, catAxisOrientation: "maxMin",
    showTitle: false, showLegend: false, showValue: true, dataLabelPosition: "outEnd",
    dataLabelColor: INK, dataLabelFontSize: 10.5, dataLabelFormatCode: '0.0"m"',
    catAxisLabelColor: INK, catAxisLabelFontSize: 10.5, showValAxis: false,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, chartColors: [BLUE], dataBorder: { pt: 0 },
  });
  s.addText([
    { text: "21 min average, start to graded thesis", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Literature dominates: extraction + hallucination check alone are ~42 minutes total across 6 runs", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Code generation and thesis writing are the next-heaviest single stages", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Same pattern as the cost breakdown — no coincidence, cost mostly tracks time here (same GPT-4o pricing throughout)", options: { bullet: true, color: BLUE, italic: true } },
  ], { x: 9.0, y: 1.8, w: 3.7, h: 4.6, fontFace: FONT, fontSize: 12.5, valign: "top", isTextBox: true, margin: 0 });
  footer(s, nextPage());
}

// ===========================================================
// NIEUW -- hypothese-uitkomsten + beoordelingsniveaus, exact de cijfers uit
// Dajo's eigen analyse (evaluation/pipeline_metrics/pipeline_metrics_report_en.html),
// over alle 13 volledige runs -- niet enkel de 6-topic-batch.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Hypothesis & Grading Outcomes");
  sectionIcon(s, ICON_WALL);
  s.addText("Across all 13 complete pipeline runs.", {
    x: 0.6, y: 1.05, w: 12.1, h: 0.3, italic: true, fontFace: FONT, fontSize: 12, color: GREY, isTextBox: true, margin: 0,
  });

  s.addText("Hypothesis outcomes  —  19 sub-experiments", { x: 0.6, y: 1.4, w: 6, h: 0.3, fontFace: FONT, fontSize: 13, bold: true, color: INK, isTextBox: true, margin: 0 });
  const verdictRows = [
    ["Confirmed", 7, GOOD], ["Partially confirmed", 1, AMBER],
    ["Inconclusive", 8, "E08E34"], ["Rejected", 3, CORAL],
  ];
  drawMiniBarChart(s, verdictRows, 0.6, 1.75, 5.9, 19);

  s.addText("Grading levels  —  160 criterion scores (16 per graded run)", { x: 6.85, y: 1.4, w: 6, h: 0.3, fontFace: FONT, fontSize: 13, bold: true, color: INK, isTextBox: true, margin: 0 });
  const gradingRows = [
    ["Insufficient or Weak", 37, "86B6EF"], ["Sufficient", 61, "3987E5"],
    ["Good or Very Good", 57, "256ABF"], ["Excellent", 5, "104281"],
  ];
  drawMiniBarChart(s, gradingRows, 6.85, 1.75, 5.9, 61);

  s.addText("Read together: the process mostly reaches a clear verdict (only 8/19 inconclusive), and the resulting documents mostly land at Sufficient or better (123/160 scores) — even though the strict quality gate (next slide) is rarely met in the narrow, mechanical sense.", {
    x: 0.6, y: 4.5, w: 12.1, h: 1.3, fontFace: FONT, fontSize: 13, valign: "top", isTextBox: true, margin: 0,
  });
  footer(s, nextPage());
}

// ===========================================================
// NIEUW -- waarom wordt de kwaliteitspoort zo weinig gehaald? Plain-text
// uitleg, bewust weinig opsmuk. Bronnen: dezelfde interpretatie-outputs +
// het eigen "topic specificity"-experiment uit het mechanische rapport.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Why Is the Quality Gate So Rarely Met?");
  sectionIcon(s, ICON_WALL);
  s.addText("Reminder: the gate requires BOTH full fidelity to the spec AND a conclusive verdict. Only 5% of sub-experiments hit both.", {
    x: 0.6, y: 1.15, w: 12.1, h: 0.5, italic: true, fontFace: FONT, fontSize: 13, color: GREY, isTextBox: true, margin: 0,
  });
  s.addText([
    { text: "It is not about how clearly the topic is defined", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 4 } },
    { text: "A more specific topic raised first-try design approval from 17% to 67% — but the quality gate stayed at 0% either way.", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 14 } },

    { text: "Historically, missing tooling in the sandbox", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 4 } },
    { text: "No PyTorch/CUDA at the time of this batch forced dummy/simulated implementations in several runs (e.g. object detection: NaN results). Fixed since.", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 14 } },

    { text: "Even with real tooling available, simplification is the default", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 4 } },
    { text: "Synthetic data, no physical device, simulated deployment — recurring reasons in the fidelity assessments, even when nothing was technically missing.", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 14 } },

    { text: "The gate can't be gamed by lowering ambition", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 4 } },
    { text: "The quality loop retries the SAME approved design (anti p-hacking) — it must implement what was promised, not a simpler substitute.", options: { bullet: true, color: INK, breakLine: true, paraSpaceAfter: 14 } },

    { text: "Net effect: the best-round fallback had to step in for 60% of sub-experiments", options: { bold: true, color: BLUE, italic: true } },
  ], { x: 0.6, y: 1.85, w: 12.1, h: 4.9, fontFace: FONT, fontSize: 14, valign: "top", isTextBox: true, margin: 0 });
  footer(s, nextPage());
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
  footer(s, nextPage());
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
    "In progress: comparing against a code-capable agentic baseline (GPT-5.3-Codex / GPT-6 Sol), which CAN execute code — a fairer, harder test. Results targeted for the next meeting",
    "Already tried GPT-6 Sol as the pipeline's own code-generation model: it silently returned empty output on every attempt (a reasoning model exhausting its token budget on hidden reasoning) — reverted to GPT-4o, a concrete lesson for the baseline comparison too",
  ],
  nextPage()
);

// ===========================================================
// 13 -- Item G: kost
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Item G — Cost");
  sectionIcon(s, ICON_WALL);
  // In volgorde van uitvoering in de pipeline (niet gesorteerd op kost) --
  // zo leest de grafiek als "waar gaat het geld naartoe onderweg", niet als
  // een willekeurige ranglijst. "Chapter writing" was een dubbeling van
  // "Thesis writing" (zelfde stage, andere log-naam) en is verwijderd.
  const stages = [
    ["Literature — extraction", 2.19], ["Literature — hallucination check", 2.29],
    ["Experiment design", 0.31], ["Code generation", 0.93],
    ["Interpretation", 0.36], ["Thesis writing", 0.90], ["Grading", 0.59],
  ];
  s.addChart("bar", [{ name: "Cost ($, total across 6 runs)", labels: stages.map(r => r[0]), values: stages.map(r => r[1]) }], {
    x: 0.6, y: 1.85, w: 7.6, h: 4.4, barDir: "bar", barGapWidthPct: 35, catAxisOrientation: "maxMin",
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
  footer(s, nextPage());
}

// ===========================================================
// De 6 onderwerpen van de formele evaluatie (22 sep) + wat er per stuk
// echt gebeurde -- rechtstreeks uit research_design/ en interpretation/
// output, geen samenvatting-van-een-samenvatting. Dit is wat Dajo bedoelde
// met "voorbeelden": welke experimenten liepen we, waar ging het mis.
// ===========================================================
{
  const s = pres.addSlide();
  titleBar(s, "Topics & Experiments Tested");
  sectionIcon(s, ICON_WALL);
  s.addText("6 topics, formal evaluation batch of 22 Sep — 1 research question each, 1-2 experiments comparing concrete design choices.", {
    x: 0.6, y: 1.1, w: 12.1, h: 0.4, italic: true, fontFace: FONT, fontSize: 12.5, color: GREY, isTextBox: true, margin: 0,
  });
  const rows = [
    ["Topic", "Compared", "Verdict", "Fidelity", "What actually happened"],
    ["Text classification\n(edge accelerators)", "NAS design vs. baseline", "Not conclusive", "Simplified", "Only logistic regression used — no real NAS or quantization"],
    ["Image classification\n(microcontrollers)", "INT8 / mixed-precision quantization", "Confirmed", "Partial", "Simulated microcontroller; only 2 of the planned quantization settings"],
    ["Keyword spotting\n(microcontrollers)", "Prototypical nets vs. baseline", "Confirmed", "Partial", "Synthetic accuracies used, not real model training"],
    ["Object detection\n(edge GPUs)", "Latency-optimized architecture", "Not conclusive", "Failed", "Sandbox missing PyTorch/CUDA at the time → NaN results"],
    ["Semantic segmentation\n(mobile)", "Latency-optimized architecture", "Confirmed", "Simplified", "No real TFLite/ONNX conversion; no physical device"],
    ["Anomaly detection\n(IoT sensor nodes)", "Novel architecture vs. baseline", "Not conclusive", "Failed", "Execution failed outright"],
  ];
  const colW = [2.15, 2.55, 1.55, 1.45, 4.4], x0 = 0.6, y0 = 1.65, rowH = 0.62;
  let cx = x0;
  const colX = colW.map(w => { const v = cx; cx += w; return v; });
  rows.forEach((row, r) => {
    const y = y0 + r * rowH;
    const header = r === 0;
    if (header) {
      s.addShape("rect", { x: x0, y, w: colW.reduce((a, b) => a + b, 0), h: rowH, fill: { color: BLUE }, line: { type: "none" } });
    } else if (r % 2 === 0) {
      s.addShape("rect", { x: x0, y, w: colW.reduce((a, b) => a + b, 0), h: rowH, fill: { color: SOFT_BLUE }, line: { type: "none" } });
    }
    row.forEach((cell, c) => {
      let color = header ? WHITE : INK;
      if (!header && c === 2) color = cell === "Confirmed" ? GOOD : AMBER;
      if (!header && c === 3) color = cell === "Failed" ? CORAL : (cell === "Partial" ? AMBER : INK);
      s.addText(cell, {
        x: colX[c] + 0.12, y, w: colW[c] - 0.2, h: rowH, valign: "middle", fontFace: FONT,
        fontSize: header ? 11.5 : 10.5, bold: header || c === 2, color, isTextBox: true, margin: 0,
      });
    });
  });
  s.addText("3 of 6 hypotheses confirmed; the other 3 inconclusive — mostly the same missing DL-tooling gap in the sandbox (PyTorch/CUDA), closed since this batch.", {
    x: 0.6, y: y0 + rows.length * rowH + 0.25, w: 12.1, h: 0.5, italic: true, fontFace: FONT, fontSize: 12.5, color: BLUE, isTextBox: true, margin: 0,
  });
  footer(s, nextPage());
}

// ===========================================================
// Sectiemarker 3: Reflection & limitations
// ===========================================================
agendaSlide(2, nextPage());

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
  nextPage()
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
  nextPage()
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
  footer(s, nextPage());
}

// ===========================================================
// Sectiemarker 4: Next steps
// ===========================================================
agendaSlide(3, nextPage());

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
  footer(s, nextPage());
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
