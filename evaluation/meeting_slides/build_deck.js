const pptxgen = require("pptxgenjs");

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.3 x 7.5in

// ---------------------------------------------------------
// Palette -- "autonomous systems" theme: near-black navy dominant,
// steel-blue secondary, mint/teal as the single sharp accent (doubles as
// the "verified / real" signal color, which ties directly into the B-item
// story). A muted coral is used ONLY inside the B comparison, for the
// "fabricated" side -- never as a general accent.
// ---------------------------------------------------------
const NAVY = "141B2D";       // dominant dark bg
const STEEL = "24365A";      // card/panel on dark bg
const ICE = "E7ECF3";        // pale panel on light bg
const WHITE = "FFFFFF";
const INK = "141B2D";        // body text on light bg
const MUTED = "6B7385";      // secondary text
const MINT = "00D9B5";       // accent -- "real / verified / positive"
const CORAL = "E8635B";      // ONLY for "fabricated" contrast in item B
const LIGHT_BG = "FAFBFC";

const FONT_HEAD = "Cambria";
const FONT_BODY = "Calibri";

function iconCircle(slide, x, y, d, bg, glyph, glyphColor, glyphSize) {
  slide.addShape("ellipse", { x, y, w: d, h: d, fill: { color: bg }, line: { type: "none" } });
  slide.addText(glyph, {
    x, y, w: d, h: d, align: "center", valign: "middle",
    fontFace: FONT_BODY, fontSize: glyphSize || d * 28, color: glyphColor, bold: true,
    isTextBox: true, margin: 0,
  });
}

function darkHeader(slide, kicker, title) {
  slide.background = { color: NAVY };
  slide.addText(kicker.toUpperCase(), {
    x: 0.6, y: 0.5, w: 12, h: 0.4, fontFace: FONT_BODY, fontSize: 12, bold: true,
    color: MINT, charSpacing: 2, isTextBox: true, margin: 0,
  });
  slide.addText(title, {
    x: 0.6, y: 0.85, w: 12.1, h: 1.0, fontFace: FONT_HEAD, fontSize: 32, bold: true,
    color: WHITE, isTextBox: true, margin: 0,
  });
}

function lightHeader(slide, kicker, title) {
  slide.background = { color: LIGHT_BG };
  slide.addText(kicker.toUpperCase(), {
    x: 0.6, y: 0.45, w: 12, h: 0.35, fontFace: FONT_BODY, fontSize: 12, bold: true,
    color: MINT === MINT ? "1C9E85" : MINT, charSpacing: 2, isTextBox: true, margin: 0,
  });
  slide.addText(title, {
    x: 0.6, y: 0.78, w: 12.1, h: 0.9, fontFace: FONT_HEAD, fontSize: 30, bold: true,
    color: INK, isTextBox: true, margin: 0,
  });
}

function footer(slide, n) {
  slide.addText(`${n}`, {
    x: 12.6, y: 7.05, w: 0.5, h: 0.3, fontFace: FONT_BODY, fontSize: 10, color: MUTED,
    align: "right", isTextBox: true, margin: 0,
  });
}

// ===========================================================
// Slide 1 -- Title
// ===========================================================
{
  const s = pres.addSlide();
  s.background = { color: NAVY };

  // motif: three faint concentric rings suggesting an iterative/self-correcting loop
  s.addShape("ellipse", { x: 9.4, y: -1.8, w: 6.5, h: 6.5, fill: { type: "none" }, line: { color: STEEL, width: 1.5 } });
  s.addShape("ellipse", { x: 10.2, y: -1.0, w: 5.0, h: 5.0, fill: { type: "none" }, line: { color: STEEL, width: 1.5 } });
  s.addShape("ellipse", { x: 11.0, y: -0.2, w: 3.5, h: 3.5, fill: { type: "none" }, line: { color: MINT, width: 2 } });

  s.addText("M.SC. THESIS PROGRESS MEETING", {
    x: 0.8, y: 2.1, w: 8, h: 0.4, fontFace: FONT_BODY, fontSize: 13, bold: true,
    color: MINT, charSpacing: 2, isTextBox: true, margin: 0,
  });
  s.addText("Evaluating the Autonomous\nResearch Pipeline", {
    x: 0.8, y: 2.55, w: 9.5, h: 1.9, fontFace: FONT_HEAD, fontSize: 44, bold: true,
    color: WHITE, isTextBox: true, margin: 0, lineSpacingMultiple: 1.05,
  });
  s.addText("Process metrics  ·  Comparison against a naive baseline  ·  Cost", {
    x: 0.8, y: 4.55, w: 9, h: 0.5, fontFace: FONT_BODY, fontSize: 16,
    color: ICE, isTextBox: true, margin: 0,
  });
  s.addText("Ghent University — Faculty of Engineering and Architecture   ·   September 24, 2026", {
    x: 0.8, y: 6.7, w: 10, h: 0.4, fontFace: FONT_BODY, fontSize: 12,
    color: MUTED, isTextBox: true, margin: 0,
  });
}

// ===========================================================
// Slide 2 -- Agenda + methodology
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Tonight's update", "Three evaluations, one question each");

  const items = [
    { g: "A", title: "Process metrics", sub: "Does the pipeline's architecture work as designed?", color: MINT },
    { g: "B", title: "vs. Naive baseline", sub: "Is a plain GPT prompt just as good?", color: CORAL },
    { g: "G", title: "Cost", sub: "Is running this actually affordable?", color: "3E63C2" },
  ];
  const colW = 3.85, gap = 0.35, startX = 0.6, y0 = 2.1;
  items.forEach((it, i) => {
    const x = startX + i * (colW + gap);
    s.addShape("roundRect", { x, y: y0, w: colW, h: 2.7, rectRadius: 0.12, fill: { color: WHITE }, line: { color: "DFE3EA", width: 1 }, shadow: { type: "outer", color: "1A1A1A", opacity: 0.12, blur: 8, offset: 3, angle: 90 } });
    iconCircle(s, x + 0.35, y0 + 0.35, 0.7, it.color, it.g, WHITE, 26);
    s.addText(it.title, { x: x + 0.35, y: y0 + 1.25, w: colW - 0.7, h: 0.5, fontFace: FONT_HEAD, fontSize: 19, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(it.sub, { x: x + 0.35, y: y0 + 1.75, w: colW - 0.7, h: 0.8, fontFace: FONT_BODY, fontSize: 13, color: MUTED, isTextBox: true, margin: 0 });
  });

  s.addText([
    { text: "Methodology", options: { bold: true, color: INK, breakLine: true } },
    { text: "13 pipeline runs evaluated — 6 new + 7 usable existing", options: { bullet: true, breakLine: true, color: MUTED } },
    { text: "All stages on GPT-4o only (multi-model comparison kept separate to avoid confounding)", options: { bullet: true, breakLine: true, color: MUTED } },
    { text: "6 new topics chosen per supervisor guidance: specified “neural architecture design for X on Y”, edge-device direction", options: { bullet: true, color: MUTED } },
  ], { x: 0.6, y: 5.15, w: 12.1, h: 1.9, fontFace: FONT_BODY, fontSize: 14, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 6 });

  footer(s, 2);
}

// ===========================================================
// Slide 3 -- Item A headline stats
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Item A — process metrics", "Headline numbers");

  const stats = [
    { v: "92%", l: "Success rate", sub: "12 of 13 runs complete" },
    { v: "21 min", l: "Avg. run time", sub: "range: 8s – 40 min" },
    { v: "95%", l: "Design loop, eventual", sub: "up from 74% first try" },
    { v: "5%", l: "Strict quality gate", sub: "of sub-experiments" },
  ];
  const w = 2.9, gap = 0.3, x0 = 0.6, y0 = 2.2;
  stats.forEach((st, i) => {
    const x = x0 + i * (w + gap);
    s.addShape("roundRect", { x, y: y0, w, h: 2.5, rectRadius: 0.1, fill: { color: WHITE }, line: { color: "DFE3EA", width: 1 } });
    s.addText(st.v, { x: x + 0.25, y: y0 + 0.35, w: w - 0.5, h: 1.0, fontFace: FONT_HEAD, fontSize: 40, bold: true, color: NAVY, isTextBox: true, margin: 0 });
    s.addText(st.l, { x: x + 0.25, y: y0 + 1.4, w: w - 0.5, h: 0.4, fontFace: FONT_BODY, fontSize: 13, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(st.sub, { x: x + 0.25, y: y0 + 1.78, w: w - 0.5, h: 0.5, fontFace: FONT_BODY, fontSize: 11, color: MUTED, isTextBox: true, margin: 0 });
    s.addShape("rect", { x, y: y0, w: 0.08, h: 2.5, fill: { color: i === 3 ? CORAL : MINT }, line: { type: "none" } });
  });

  s.addText("13 complete pipeline runs, mechanically evaluated from logged process data — no LLM judged these numbers.", {
    x: 0.6, y: 5.1, w: 12.1, h: 0.5, fontFace: FONT_BODY, fontSize: 13, italic: true, color: MUTED, isTextBox: true, margin: 0,
  });
  footer(s, 3);
}

// ===========================================================
// Slide 4 -- Self-correction loop chart
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Item A — self-correction", "Does the retry loop actually help?");

  const chartData = [
    {
      name: "First attempt",
      labels: ["Design loop", "Quality loop"],
      values: [74, 0],
    },
    {
      name: "Eventual",
      labels: ["Design loop", "Quality loop"],
      values: [95, 5],
    },
  ];
  s.addChart("bar", chartData, {
    x: 0.6, y: 1.9, w: 7.1, h: 4.3,
    barDir: "col", barGapWidthPct: 40,
    showTitle: false,
    showLegend: true, legendPos: "b", legendColor: MUTED, legendFontSize: 12,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 12, dataLabelFormatCode: '0"%"',
    catAxisLabelColor: INK, catAxisLabelFontSize: 13,
    valAxisLabelColor: MUTED, valAxisLabelFontSize: 11, valAxisMaxVal: 110, showValAxis: false,
    valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [STEEL, MINT],
    dataBorder: { pt: 0 },
  });

  s.addText([
    { text: "Design loop", options: { bold: true, color: INK, breakLine: true } },
    { text: "74% → 95%  (+21 points from revision) — clearly works", options: { bullet: true, color: MUTED, breakLine: true, paraSpaceAfter: 14 } },
    { text: "Quality loop", options: { bold: true, color: INK, breakLine: true } },
    { text: "0% → 5%  (+5 points) — helps, but the strict gate", options: { bullet: true, color: MUTED, breakLine: true } },
    { text: "(full fidelity + conclusive verdict) is rarely met", options: { bullet: false, color: MUTED, breakLine: true, paraSpaceAfter: 14 } },
    { text: "Best-attempt fallback intervenes 60% of the time", options: { bullet: true, color: CORAL, bold: true } },
  ], { x: 8.0, y: 2.0, w: 4.7, h: 4.2, fontFace: FONT_BODY, fontSize: 14, valign: "top", isTextBox: true, margin: 0 });

  footer(s, 4);
}

// ===========================================================
// Slide 5 -- Bottleneck chart
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Item A — bottleneck analysis", "Where does the time actually go?");

  const stages = [
    ["Literature — hallucination check", 22.5],
    ["Literature — extraction", 19.5],
    ["Code generation", 8.8],
    ["Thesis writing", 7.6],
    ["Grading", 4.4],
    ["Chapter writing", 3.9],
    ["Experiment design", 3.0],
    ["Interpretation", 3.0],
  ];
  s.addChart("bar", [{
    name: "Minutes (total, across 6 runs)",
    labels: stages.map(r => r[0]),
    values: stages.map(r => r[1]),
  }], {
    x: 0.6, y: 1.9, w: 12.1, h: 4.5,
    barDir: "bar", barGapWidthPct: 35,
    showTitle: false, showLegend: false,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 11, dataLabelFormatCode: '0.0" min"',
    catAxisLabelColor: INK, catAxisLabelFontSize: 12,
    showValAxis: false, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [MINT],
    dataBorder: { pt: 0 },
  });
  s.addText("Not the “heavy reasoning” stages — the two literature-checking steps dominate, because they run once per scanned paper.", {
    x: 0.6, y: 6.55, w: 12.1, h: 0.5, fontFace: FONT_BODY, fontSize: 13, italic: true, color: MUTED, isTextBox: true, margin: 0,
  });
  footer(s, 5);
}

// ===========================================================
// Slide 6 -- Specificity effect (direct response to supervisors)
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Item A — direct response to your feedback", "Does a more specific topic help?");

  s.addText("“Specify topic further”  →  tested: generic vs. specified topics", {
    x: 0.6, y: 1.75, w: 12, h: 0.45, fontFace: FONT_BODY, fontSize: 14, italic: true, color: MUTED, isTextBox: true, margin: 0,
  });

  s.addChart("bar", [
    { name: "Generic (n=4)", labels: ["Design 1st-try", "Quality gate"], values: [17, 0] },
    { name: "Specified (n=6)", labels: ["Design 1st-try", "Quality gate"], values: [67, 0] },
  ], {
    x: 0.6, y: 2.3, w: 7.1, h: 4.0,
    barDir: "col", barGapWidthPct: 40,
    showTitle: false,
    showLegend: true, legendPos: "b", legendColor: MUTED, legendFontSize: 12,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 12, dataLabelFormatCode: '0"%"',
    catAxisLabelColor: INK, catAxisLabelFontSize: 13,
    showValAxis: false, valAxisMaxVal: 80,
    valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [STEEL, MINT],
    dataBorder: { pt: 0 },
  });

  s.addText([
    { text: "+50 points on design quality", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "A specified topic clearly needs fewer revision rounds at the design stage", options: { bullet: true, color: MUTED, breakLine: true, paraSpaceAfter: 16 } },
    { text: "No change on the strict quality gate", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Specificity doesn’t fix the deeper limitation: sandbox lacks real ML tooling → synthetic data / mock implementations", options: { bullet: true, color: MUTED } },
  ], { x: 8.0, y: 2.3, w: 4.7, h: 4.2, fontFace: FONT_BODY, fontSize: 13.5, valign: "top", isTextBox: true, margin: 0 });

  footer(s, 6);
}

// ===========================================================
// Slide 7 -- Item B core comparison
// ===========================================================
{
  const s = pres.addSlide();
  darkHeader(s, "Item B — vs. naive baseline", "“Why not just ask ChatGPT?”");

  const colW = 5.75, y0 = 2.05, h = 4.6;
  // Fabricated card
  s.addShape("roundRect", { x: 0.6, y: y0, w: colW, h, rectRadius: 0.1, fill: { color: STEEL }, line: { color: CORAL, width: 1.5 } });
  iconCircle(s, 0.95, y0 + 0.35, 0.5, CORAL, "✕", WHITE, 18);
  s.addText("Naive baseline", { x: 1.65, y: y0 + 0.38, w: 4.3, h: 0.45, fontFace: FONT_HEAD, fontSize: 18, bold: true, color: WHITE, isTextBox: true, margin: 0 });
  s.addText("same topic: low-latency object detection on edge GPUs", { x: 0.95, y: y0 + 0.95, w: colW - 0.7, h: 0.4, fontFace: FONT_BODY, fontSize: 11.5, italic: true, color: ICE, isTextBox: true, margin: 0 });
  s.addText([
    { text: "One text completion. No dataset, no model, no run:", options: { color: ICE, breakLine: true, paraSpaceAfter: 8 } },
    { text: "Invents a full comparison table (YOLOv3 / MobileNetV2 / TinySSD / “Proposed”)", options: { bullet: true, color: WHITE, breakLine: true } },
    { text: "‘58.2% mAP, 24ms latency’ — numbers with nothing behind them", options: { bullet: true, color: WHITE, breakLine: true } },
    { text: "27 fabricated quantitative claims across 6 topics", options: { bullet: true, color: MINT, bold: true } },
  ], { x: 0.95, y: y0 + 1.5, w: colW - 0.7, h: 2.9, fontFace: FONT_BODY, fontSize: 13, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 6 });

  // Real card
  const x2 = 0.6 + colW + 0.4;
  s.addShape("roundRect", { x: x2, y: y0, w: colW, h, rectRadius: 0.1, fill: { color: STEEL }, line: { color: MINT, width: 1.5 } });
  iconCircle(s, x2 + 0.35, y0 + 0.35, 0.5, MINT, "✓", NAVY, 18);
  s.addText("Pipeline", { x: x2 + 1.05, y: y0 + 0.38, w: 4.3, h: 0.45, fontFace: FONT_HEAD, fontSize: 18, bold: true, color: WHITE, isTextBox: true, margin: 0 });
  s.addText("same topic, same day", { x: x2 + 0.35, y: y0 + 0.95, w: colW - 0.7, h: 0.4, fontFace: FONT_BODY, fontSize: 11.5, italic: true, color: ICE, isTextBox: true, margin: 0 });
  s.addText([
    { text: "Code generated, actually executed in a sandbox:", options: { color: ICE, breakLine: true, paraSpaceAfter: 8 } },
    { text: "0.0352s → 0.0200s latency, 74.8% → 80.1% accuracy — from real output.json", options: { bullet: true, color: WHITE, breakLine: true } },
    { text: "Openly flags its own limits: synthetic data, mock implementation", options: { bullet: true, color: WHITE, breakLine: true } },
    { text: "61 / 61 citations arXiv-verified as real", options: { bullet: true, color: MINT, bold: true } },
  ], { x: x2 + 0.35, y: y0 + 1.5, w: colW - 0.7, h: 2.9, fontFace: FONT_BODY, fontSize: 13, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 6 });

  footer(s, 7);
}

// ===========================================================
// Slide 8 -- citations chart
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Item B — citation integrity", "Real anchors, fabricated details");

  s.addChart("bar", [{
    name: "Citations",
    labels: ["Pipeline (arXiv-verified)", "Baseline (unverified)"],
    values: [61, 26],
  }], {
    x: 0.6, y: 2.0, w: 7.3, h: 3.2,
    barDir: "bar", barGapWidthPct: 50,
    showTitle: false, showLegend: false,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 14,
    catAxisLabelColor: INK, catAxisLabelFontSize: 13,
    showValAxis: false, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [MINT, CORAL],
    dataBorder: { pt: 0 },
  });

  s.addText([
    { text: "The baseline reads as genuinely academic", options: { bold: true, color: INK, breakLine: true, paraSpaceAfter: 8 } },
    { text: "Names real, well-known papers (MobileNet, EfficientNet)…", options: { bullet: true, color: MUTED, breakLine: true } },
    { text: "…alongside citations that could not be matched to anything real", options: { bullet: true, color: MUTED, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Classic hallucination pattern: real anchors + fabricated details, never checked by the model itself", options: { bullet: true, color: INK, bold: true } },
  ], { x: 8.2, y: 2.1, w: 4.5, h: 3.2, fontFace: FONT_BODY, fontSize: 13, valign: "top", isTextBox: true, margin: 0 });

  s.addShape("roundRect", { x: 0.6, y: 5.6, w: 12.1, h: 0.9, rectRadius: 0.08, fill: { color: ICE }, line: { type: "none" } });
  s.addText("Honest caveat: automated per-citation verification hit arXiv's rate limit — the qualitative pattern is clear from the text itself, but not every citation was individually checked tonight.", {
    x: 0.9, y: 5.72, w: 11.5, h: 0.7, fontFace: FONT_BODY, fontSize: 12.5, italic: true, color: INK, valign: "middle", isTextBox: true, margin: 0,
  });
  footer(s, 8);
}

// ===========================================================
// Slide 9 -- Cost
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Item G — cost", "Is this actually affordable?");

  const stages = [
    ["Literature — hallucination check", 2.29],
    ["Literature — extraction", 2.19],
    ["Code generation", 0.93],
    ["Thesis writing", 0.90],
    ["Grading", 0.59],
    ["Interpretation", 0.36],
    ["Chapter writing", 0.31],
    ["Experiment design", 0.31],
  ];
  s.addChart("bar", [{
    name: "Cost ($, total across 6 runs)",
    labels: stages.map(r => r[0]),
    values: stages.map(r => r[1]),
  }], {
    x: 0.6, y: 1.95, w: 7.6, h: 4.4,
    barDir: "bar", barGapWidthPct: 35,
    showTitle: false, showLegend: false,
    showValue: true, dataLabelPosition: "outEnd", dataLabelColor: INK, dataLabelFontSize: 11, dataLabelFormatCode: '"$"0.00',
    catAxisLabelColor: INK, catAxisLabelFontSize: 11.5,
    showValAxis: false, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    chartColors: [MINT],
    dataBorder: { pt: 0 },
  });

  s.addShape("roundRect", { x: 8.55, y: 2.2, w: 4.15, h: 2.0, rectRadius: 0.1, fill: { color: NAVY }, line: { type: "none" } });
  s.addText("$1.36", { x: 8.55, y: 2.45, w: 4.15, h: 1.0, align: "center", fontFace: FONT_HEAD, fontSize: 46, bold: true, color: MINT, isTextBox: true, margin: 0 });
  s.addText("avg. cost per complete,\nautonomously generated thesis", { x: 8.55, y: 3.4, w: 4.15, h: 0.7, align: "center", fontFace: FONT_BODY, fontSize: 12.5, color: ICE, isTextBox: true, margin: 0 });

  s.addText([
    { text: "$8.17 total across 6 complete runs", options: { bullet: true, color: MUTED, breakLine: true } },
    { text: "GPT-4o list pricing applied to already-logged tokens — zero new spend to produce this", options: { bullet: true, color: MUTED, breakLine: true } },
    { text: "Literature-checking stages dominate cost, not the “heavy reasoning” steps", options: { bullet: true, color: MUTED } },
  ], { x: 8.55, y: 4.5, w: 4.15, h: 2.0, fontFace: FONT_BODY, fontSize: 12.5, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 8 });

  footer(s, 9);
}

// ===========================================================
// Slide 10 -- Why A+B+G together
// ===========================================================
{
  const s = pres.addSlide();
  darkHeader(s, "Putting it together", "Why these three, not just one");

  const items = [
    { g: "A", q: "Does the process work\nas designed?", a: "internal validity", color: MINT },
    { g: "B", q: "Does it produce something\na trivial prompt can’t?", a: "comparative validity", color: CORAL },
    { g: "G", q: "Is it practical\nto actually use?", a: "feasibility", color: "5B8DEF" },
  ];
  const colW = 3.85, gap = 0.35, x0 = 0.6, y0 = 2.1;
  items.forEach((it, i) => {
    const x = x0 + i * (colW + gap);
    s.addShape("roundRect", { x, y: y0, w: colW, h: 3.6, rectRadius: 0.12, fill: { color: STEEL }, line: { type: "none" } });
    iconCircle(s, x + (colW - 0.8) / 2, y0 + 0.4, 0.8, it.color, it.g, NAVY, 30);
    s.addText(it.q, { x: x + 0.3, y: y0 + 1.5, w: colW - 0.6, h: 1.1, align: "center", fontFace: FONT_BODY, fontSize: 15, bold: true, color: WHITE, isTextBox: true, margin: 0 });
    s.addText(it.a, { x: x + 0.3, y: y0 + 2.7, w: colW - 0.6, h: 0.5, align: "center", fontFace: FONT_BODY, fontSize: 12.5, italic: true, color: it.color, isTextBox: true, margin: 0 });
  });

  s.addText("Each one alone is arguable. Together: the pipeline works (A), on something a trivial approach can’t match (B), affordably (G).", {
    x: 0.6, y: 6.0, w: 12.1, h: 0.6, align: "center", fontFace: FONT_BODY, fontSize: 15, italic: true, color: ICE, isTextBox: true, margin: 0,
  });
  footer(s, 10);
}

// ===========================================================
// Slide 11 -- Honest limitations
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Stated honestly", "Limitations");

  const lims = [
    ["N=1 per new topic", "Each of the 6 new (application × device) combinations has a single run — indicative, not statistically robust."],
    ["Quality gate rarely met, even with specificity", "Appears to stem from the sandbox’s lack of real ML tooling, not from topic clarity."],
    ["Citations not individually verified", "arXiv rate limit tonight — qualitative pattern clear, exact fabrication count is not."],
    ["One run per baseline topic", "A naive prompt’s output can vary — this is a single sample, not an average."],
  ];
  const colW = 5.85, rowH = 2.0, x0 = 0.6, y0 = 1.9, gapX = 0.4, gapY = 0.3;
  lims.forEach((it, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = x0 + col * (colW + gapX);
    const y = y0 + row * (rowH + gapY);
    s.addShape("roundRect", { x, y, w: colW, h: rowH, rectRadius: 0.08, fill: { color: WHITE }, line: { color: "DFE3EA", width: 1 } });
    iconCircle(s, x + 0.3, y + 0.3, 0.45, "F2A93C", "!", WHITE, 16);
    s.addText(it[0], { x: x + 0.9, y: y + 0.22, w: colW - 1.2, h: 0.6, fontFace: FONT_BODY, fontSize: 14.5, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(it[1], { x: x + 0.3, y: y + 0.95, w: colW - 0.6, h: 0.95, fontFace: FONT_BODY, fontSize: 12, color: MUTED, isTextBox: true, margin: 0 });
  });
  footer(s, 11);
}

// ===========================================================
// Slide 12 -- Next steps
// ===========================================================
{
  const s = pres.addSlide();
  lightHeader(s, "Roadmap", "What's next");

  const steps = [
    { n: "Now", t: "Discuss today’s results", d: "align on interpretation before spending further budget" },
    { n: "Next", t: "Architecture changes", d: "based on today’s feedback" },
    { n: "Then", t: "Item F — reproducibility", d: "re-run on the updated architecture, not the current one — avoids wasted budget" },
    { n: "In parallel", t: "Item D — human evaluation", d: "arranging rater + blind rubric now (longest lead time)" },
  ];
  const y0 = 2.0, rowH = 1.1, gap = 0.15;
  steps.forEach((st, i) => {
    const y = y0 + i * (rowH + gap);
    s.addShape("roundRect", { x: 0.6, y, w: 12.1, h: rowH, rectRadius: 0.08, fill: { color: i === 2 ? ICE : WHITE }, line: { color: "DFE3EA", width: 1 } });
    s.addText(st.n.toUpperCase(), { x: 0.9, y: y + 0.15, w: 1.6, h: 0.8, fontFace: FONT_BODY, fontSize: 11, bold: true, color: i === 2 ? "1C9E85" : MUTED, valign: "middle", isTextBox: true, margin: 0 });
    s.addText(st.t, { x: 2.6, y: y + 0.12, w: 4.3, h: 0.85, fontFace: FONT_HEAD, fontSize: 15, bold: true, color: INK, valign: "middle", isTextBox: true, margin: 0 });
    s.addText(st.d, { x: 7.0, y: y + 0.12, w: 5.4, h: 0.85, fontFace: FONT_BODY, fontSize: 12.5, color: MUTED, valign: "middle", isTextBox: true, margin: 0 });
  });
  footer(s, 12);
}

// ===========================================================
// Slide 13 -- Thank you
// ===========================================================
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  s.addShape("ellipse", { x: -2.0, y: 4.2, w: 6.0, h: 6.0, fill: { type: "none" }, line: { color: STEEL, width: 1.5 } });
  s.addShape("ellipse", { x: -1.2, y: 5.0, w: 4.4, h: 4.4, fill: { type: "none" }, line: { color: MINT, width: 2 } });
  s.addText("Thank you", {
    x: 0.8, y: 2.9, w: 8, h: 1.1, fontFace: FONT_HEAD, fontSize: 44, bold: true, color: WHITE, isTextBox: true, margin: 0,
  });
  s.addText("Questions & discussion", {
    x: 0.8, y: 3.85, w: 8, h: 0.6, fontFace: FONT_BODY, fontSize: 18, color: ICE, isTextBox: true, margin: 0,
  });
}

pres.writeFile({ fileName: "Thesis_Evaluation_Meeting.pptx" }).then(() => {
  console.log("Written: Thesis_Evaluation_Meeting.pptx");
});
