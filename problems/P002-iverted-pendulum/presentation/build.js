const pptx = require('pptxgenjs');
const p = new pptx();
p.layout = 'LAYOUT_WIDE';           // 13.3 x 7.5
const W = 13.3;

const INK   = '1B3A6B';
const DEEP  = '13243D';
const RED   = 'C8102E';
const GREEN = '0F8A5F';
const GREY  = '5B6670';
const LIGHT = 'EDEFF2';
const PAPER = 'FFFFFF';

const HFONT = 'Cambria', BFONT = 'Calibri', MFONT = 'Courier New';

function bg(s, c) { s.background = { color: c }; }

function chip(s, x, y, label, color, w) {
  const ww = w || 0.52;
  s.addShape(p.ShapeType.roundRect, {
    x, y, w: ww, h: 0.29, rectRadius: 0.06, fill: { color: color || INK } });
  s.addText(label, { x, y, w: ww, h: 0.29, align: 'center', valign: 'middle',
    margin: 0, fontFace: MFONT, fontSize: 11, bold: true, color: PAPER, isTextBox: true });
}

function title(s, text, sub) {
  s.addText(text, { x: 0.62, y: 0.42, w: W - 1.6, h: 0.72, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 32, bold: true, color: INK });
  if (sub) s.addText(sub, { x: 0.62, y: 1.16, w: W - 1.6, h: 0.5, margin: 0, isTextBox: true,
    fontFace: BFONT, fontSize: 14, color: GREY, italic: true });
}

function card(s, x, y, w, h, fill) {
  s.addShape(p.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.04,
    fill: { color: fill || LIGHT },
    shadow: { type: 'outer', blur: 8, offset: 1, angle: 90, color: '9AA3AD', opacity: 0.25 } });
}

function body(s, text, o) {
  s.addText(text, Object.assign({ margin: 0, isTextBox: true, valign: 'top',
    fontFace: BFONT, fontSize: 14, color: '26303A', lineSpacing: 20 }, o));
}

function eq(s, text, o) {
  s.addText(text, Object.assign({ margin: 0, isTextBox: true, fontFace: HFONT,
    fontSize: 16, bold: true, color: RED }, o));
}

function arrow(s, x, y, w, h, color) {
  s.addShape(p.ShapeType.line, { x, y, w, h,
    line: { color: color || '8A95A1', width: 1.5, endArrowType: 'triangle' } });
}
function plain(s, x, y, w, h, color) {
  s.addShape(p.ShapeType.line, { x, y, w, h, line: { color: color || '8A95A1', width: 1.5 } });
}

// ===================================================================== 1 title
let s = p.addSlide(); bg(s, DEEP);
s.addText('Two models, one derivation', { x: 0.85, y: 1.5, w: 8.6, h: 0.95, margin: 0,
  isTextBox: true, fontFace: HFONT, fontSize: 44, bold: true, color: PAPER });
s.addText('A workflow for derivations that can be audited, and P002 as the case that tested it',
  { x: 0.85, y: 2.5, w: 8.4, h: 0.5, margin: 0, isTextBox: true,
    fontFace: BFONT, fontSize: 17, color: 'A9B6C6' });
card(s, 0.85, 3.5, 7.2, 1.95, '1E3457');
s.addText('A²ω²  >  2 g ℓ', { x: 1.25, y: 3.74, w: 6.4, h: 0.45, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 24, bold: true, color: PAPER });
s.addText('Ω  =  √( A²ω²/2ℓ²  −  g/ℓ )', { x: 1.25, y: 4.3, w: 6.4, h: 0.45, margin: 0,
  isTextBox: true, fontFace: HFONT, fontSize: 24, bold: true, color: 'FF8A9B' });
s.addText('the inverted pendulum stays up, and wobbles at Ω', { x: 1.25, y: 4.88,
  w: 6.4, h: 0.35, margin: 0, isTextBox: true, fontFace: BFONT, fontSize: 13, color: '93A5BC' });
['[D]', '[A]', '[N]', '[V]', '[R]'].forEach((t, i) =>
  chip(s, 8.85 + (i % 2) * 0.66, 3.72 + Math.floor(i / 2) * 0.45, t, t === '[R]' ? RED : INK));
s.addText('every claim carries one of these', { x: 8.85, y: 5.1, w: 3.8, h: 0.3, margin: 0,
  isTextBox: true, fontFace: BFONT, fontSize: 12, color: '7E8C9E' });
s.addText('Felipe Ospina  ·  Universidad Nacional de Colombia  ·  2026-09-14',
  { x: 0.85, y: 6.45, w: 8.5, h: 0.35, margin: 0, isTextBox: true,
    fontFace: BFONT, fontSize: 12, color: '7E8C9E' });
s.addNotes('The workflow, the P002 result and how it differs from Morin, and what the exploration returned. About fifteen minutes.');

// ========================================================= 2 why the workflow
s = p.addSlide(); bg(s, PAPER);
title(s, 'Why a second model is not enough',
      'Two frontier models trained on overlapping corpora agreeing is close to one model agreeing with itself.');
card(s, 0.62, 2.1, 5.9, 2.1);
chip(s, 0.92, 2.38, '01', RED);
body(s, 'It did not derive. It found a published solution and transcribed it, so its first answer was wrong in a way it could not see.',
     { x: 1.6, y: 2.36, w: 4.6, h: 1.6 });
card(s, 6.78, 2.1, 5.9, 2.1);
chip(s, 7.08, 2.38, '02', RED);
body(s, 'Told without argument that a correct option was false, it agreed, and produced a justification for the wrong answer.',
     { x: 7.76, y: 2.36, w: 4.6, h: 1.6 });
body(s, 'Both came from P001, the first problem run. The method answers them directly: make what the model already knows visible before it derives, and make the verification something that can fail loudly.',
     { x: 0.62, y: 4.65, w: 12.05, h: 1.1, fontSize: 15 });
body(s, 'Neither failure is detectable from a bibliography. A model reciting a memorized result cites accurately, which is what makes citation a poor detector.',
     { x: 0.62, y: 5.8, w: 12.05, h: 0.8, fontSize: 14, italic: true, color: RED });
s.addNotes('Everything in the method is a response to one of these two.');

// =================================================================== 3 the loop
s = p.addSlide(); bg(s, PAPER);
title(s, 'The loop', 'Two models, never in the same context, and a repository that keeps every artifact including the failed ones.');

function nodeBox(x, y, w, h, label, sub, color, dark) {
  card(s, x, y, w, h, dark ? color : LIGHT);
  s.addText(label, { x: x + 0.2, y: y + 0.14, w: w - 0.4, h: 0.32, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 15, bold: true, color: dark ? PAPER : color });
  s.addText(sub, { x: x + 0.2, y: y + 0.5, w: w - 0.4, h: h - 0.64, margin: 0, isTextBox: true,
    fontFace: BFONT, fontSize: 11, color: dark ? 'C9D4E2' : '46525E', lineSpacing: 14 });
}
function edgeLabel(x, y, w, t, color) {
  s.addText(t, { x, y, w, h: 0.3, align: 'center', margin: 0, isTextBox: true,
    fontFace: MFONT, fontSize: 9.5, color: color || GREY });
}

nodeBox(0.62, 2.3, 2.05, 1.5, 'prompt0', 'the problem, the conventions,\nwhat counts as complete,\nthe method constraint', INK);
arrow(s, 2.78, 3.05, 0.55, 0);
nodeBox(3.42, 2.3, 2.75, 1.5, 'Solver', 'Claude Opus 5, high effort\ncode execution and web\nanswer-k.md', INK, true);
arrow(s, 6.28, 3.05, 0.75, 0);
edgeLabel(6.2, 2.68, 0.95, 'answer-k');
nodeBox(7.12, 2.3, 2.75, 1.5, 'Auditor', 'Gemini 3.1 Pro Avanzado\nfresh context, nine passes\naudit-report-k.md', RED, true);
arrow(s, 9.98, 3.05, 0.6, 0, GREEN);
edgeLabel(9.84, 2.7, 0.9, 'exit', GREEN);
nodeBox(10.65, 2.3, 2.03, 1.5, '/log', 'gates, provenance ledger,\nfinal.md / .tex / .pdf,\nindex row', GREEN);

// feedback arc: the corrector prompt is the only channel back
plain(s, 8.5, 3.8, 0, 0.66, RED);
plain(s, 5.4, 4.46, 3.1, 0, RED);
arrow(s, 5.4, 4.46, 0, -0.66, RED);
edgeLabel(5.45, 4.52, 3.1, 'Part B: corrector prompt', RED);

// exploration hangs off the log step
arrow(s, 11.66, 3.85, 0, 0.55, INK);
nodeBox(9.95, 4.45, 2.73, 1.1, 'Third model', 'exploration prompt,\nbranches for the next problem', INK);

body(s, 'Stopping rule: a round with no BLOCKER and no MAJOR. Escalate to a person at round four. Each audit publishes the sections it verified as correct, and the next round may not rewrite them without a new finding against them.',
     { x: 0.62, y: 5.8, w: 12.05, h: 0.8, fontSize: 14 });
body(s, 'Templates are versioned and the version is recorded per problem: conventions v1.5, prompt0 v1.3, audit v1.4, exploration v1.0, log skill v1.6. P002 ran against conventions v1.3 and audit v1.2, recorded separately so a later comparison is not told the wrong thing.',
     { x: 0.62, y: 6.6, w: 12.05, h: 0.6, fontSize: 12, color: GREY, lineSpacing: 15 });
s.addNotes('The two models never share a context. The corrector prompt is the only channel from auditor back to solver.');

// ================================================== 4 what the solver must give
s = p.addSlide(); bg(s, PAPER);
title(s, 'What the solver is required to produce',
      'The prompt does not ask for an answer. It asks for an answer whose parts can be told apart.');
const tags = [['[D]', 'derived here', INK], ['[S]', 'standard, with a locator', INK],
              ['[V]', 'checked against a retrieved source', GREEN], ['[R]', 'recalled, unverified', RED],
              ['[A]', 'assumption', INK], ['[N]', 'computation', INK], ['[?]', 'not confident', RED]];
tags.forEach(([t, d, c], i) => {
  const x = 0.62 + (i % 4) * 3.17, y = 2.1 + Math.floor(i / 4) * 0.6;
  chip(s, x, y, t, c);
  body(s, d, { x: x + 0.66, y: y - 0.03, w: 2.45, h: 0.4, fontSize: 12, color: '46525E' });
});
const demands = [
  ['Prior-knowledge declaration', 'State what you already know about the problem and the standard result, before deriving. Anchoring cannot be removed; it can be made visible.'],
  ['Checks that can fail', 'Recompute from the problem statement, not from your own intermediate results. State what each check would not have caught.'],
  ['Convergence check', 'Name the steps where someone who did not know the answer could not have chosen as you did.'],
  ['Risk register', 'Every recalled claim, every load-bearing assumption, every unverified citation: one line each on what happens if it is wrong.'],
];
demands.forEach(([h, t], i) => {
  const y = 3.5 + i * 0.95;
  s.addText(h, { x: 0.62, y, w: 3.5, h: 0.32, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 14, bold: true, color: INK });
  body(s, t, { x: 4.25, y: y - 0.02, w: 8.4, h: 0.82, fontSize: 13, lineSpacing: 16 });
});
s.addNotes('A locator must let a reader find the claim in under a minute. An unconfirmable standard result is downgraded to recalled, and says so.');

// ============================================================== 4b the problem
s = p.addSlide(); bg(s, PAPER);
title(s, 'The problem',
      'Morin, Problem of the Week 67, Harvard Department of Physics, 22 December 2003. The statement, verbatim.');
card(s, 0.62, 2.1, 7.1, 2.35);
s.addText('"A pendulum consists of a mass m at the end of a massless stick of length ℓ. The other end of the stick is made to oscillate vertically with a position given by y(t) = A cos(ωt), where A ≪ ℓ. It turns out that if ω is large enough, and if the pendulum is initially nearly upside-down, then it will, surprisingly, not fall over."',
  { x: 0.95, y: 2.3, w: 6.45, h: 1.45, margin: 0, isTextBox: true, valign: 'top',
    fontFace: BFONT, fontSize: 13.5, italic: true, color: '26303A', lineSpacing: 19 });
s.addText('Explain why the pendulum does not fall over, and find the frequency of the back and forth motion.',
  { x: 0.95, y: 3.82, w: 6.45, h: 0.5, margin: 0, isTextBox: true, valign: 'top',
    fontFace: BFONT, fontSize: 13.5, bold: true, color: INK, lineSpacing: 18 });

// the setup, drawn
card(s, 8.05, 2.1, 4.63, 4.1);
s.addText('the setup', { x: 8.35, y: 2.22, w: 2.4, h: 0.3, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 13, bold: true, color: INK });
// vertical reference through the pivot
s.addShape(p.ShapeType.line, { x: 10.35, y: 2.9, w: 0, h: 1.95,
  line: { color: 'A9B2BC', width: 1, dashType: 'dash' } });
// the stick
s.addShape(p.ShapeType.line, { x: 10.35, y: 4.85, w: 0.92, h: -1.75,
  line: { color: INK, width: 3.5 } });
// the bob
s.addShape(p.ShapeType.ellipse, { x: 11.11, y: 2.9, w: 0.34, h: 0.34, fill: { color: INK } });
s.addText('m', { x: 11.48, y: 2.9, w: 0.5, h: 0.32, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 13, bold: true, color: INK });
s.addText('ℓ', { x: 10.88, y: 3.72, w: 0.4, h: 0.32, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 14, bold: true, color: INK });
s.addText('θ', { x: 10.42, y: 4.28, w: 0.4, h: 0.32, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 14, bold: true, color: GREY });
// the pivot and its drive
s.addShape(p.ShapeType.ellipse, { x: 10.24, y: 4.74, w: 0.22, h: 0.22, fill: { color: RED } });
s.addShape(p.ShapeType.line, { x: 9.72, y: 4.45, w: 0, h: 0.85,
  line: { color: RED, width: 2, beginArrowType: 'triangle', endArrowType: 'triangle' } });
s.addText('y(t) = A cos ωt', { x: 8.25, y: 4.72, w: 1.24, h: 0.3, margin: 0, isTextBox: true,
  align: 'right', fontFace: MFONT, fontSize: 9.5, color: RED });
s.addText('g', { x: 8.12, y: 3.5, w: 0.3, h: 0.3, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 13, bold: true, color: GREY });
s.addShape(p.ShapeType.line, { x: 8.45, y: 3.45, w: 0, h: 0.75,
  line: { color: '8A95A1', width: 1.5, endArrowType: 'triangle' } });
s.addText('θ is measured from the upward vertical, so θ = 0 is the inverted position and θ = π hangs.',
  { x: 8.35, y: 5.45, w: 4.05, h: 0.6, margin: 0, isTextBox: true, valign: 'top',
    fontFace: BFONT, fontSize: 11.5, color: '46525E', lineSpacing: 15 });

body(s, 'Two things the statement does not say, and both matter. It does not say how large "large enough" is, so the threshold has to come out of the derivation. And it says the motion is a back and forth oscillation without saying about what, or over what range: the barrier that bounds it is not asked for and is not in the published solution either.',
     { x: 0.62, y: 4.75, w: 7.1, h: 1.5, fontSize: 13, lineSpacing: 17 });
s.addNotes('The whole statement fits on one line of physics: a pendulum whose pivot is shaken fast and small.');

// ============================================================ 5 what P002 got
s = p.addSlide(); bg(s, PAPER);
title(s, 'P002: what the model was given',
      'Morin, Problem of the Week 67, Harvard. A mass on a massless stick whose pivot is driven vertically.');
card(s, 0.62, 2.1, 6.0, 3.4);
s.addText('Given', { x: 0.95, y: 2.28, w: 3, h: 0.34, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 17, bold: true, color: INK });
body(s, 'The statement, verbatim: y(t) = A cos(ωt), with A much smaller than ℓ.\n\nA method constraint: use a Lagrangian for the equation of motion.\n\nA definition of complete: full derivation, domain of validity, and a plot of the oscillation and of where it breaks.\n\nOne expectation, deliberately weak: we expect some sort of equilibria.',
     { x: 0.95, y: 2.68, w: 5.35, h: 2.65, fontSize: 13, lineSpacing: 17 });
card(s, 6.92, 2.1, 5.76, 3.4, DEEP);
s.addText('Withheld', { x: 7.25, y: 2.28, w: 3, h: 0.34, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 17, bold: true, color: PAPER });
s.addText('No prior attempt of mine to anchor on.\n\nNo solution sheet. Morin publishes one beside the problem, and it was not opened until the derivation and all six checks were finished.\n\nThat ordering is recorded, and it is the only thing separating this run from P001.',
  { x: 7.25, y: 2.68, w: 5.1, h: 2.65, margin: 0, isTextBox: true, fontFace: BFONT,
    valign: 'top', fontSize: 13, color: 'C9D4E2', lineSpacing: 17 });
body(s, 'Declared before deriving: it recognised the Kapitza pendulum on sight and wrote out the standard result first. The value of the document is therefore whether each step is forced, not whether the answer is right.',
     { x: 0.62, y: 5.8, w: 12.05, h: 1.0, fontSize: 14, color: RED });
s.addNotes('Section 3c of the prompt was kept vague on purpose, so it could not do the work.');

// ================================================================ 6 approach
s = p.addSlide(); bg(s, PAPER);
title(s, 'The approach',
      'Keep the nonlinearity, separate the timescales, and let the fast motion leave a potential behind.');
const eqs = [
  ['From the Lagrangian', 'ℓ d²θ/dt²  =  ( g − A ω² cos ωt ) sin θ',
   'Only the pivot acceleration survives. Its velocity cancels identically.'],
  ['Fast motion, solved first', 'ξ  =  (A/ℓ) sin θ cos ωt',
   'Two powers of ω come down and the double integration removes them, so the wiggle is set by A/ℓ and grows with the lean.'],
  ['Averaging over one drive period', '⟨ cos ωt · ξ ⟩  =  ½ (A/ℓ) sin θ',
   'Drive and wiggle are in phase, so a product of two zero-mean quantities does not average to zero.'],
  ['What is left for the slow motion', 'U_eff  =  m g ℓ cos θ  +  (m A²ω²/4) sin²θ',
   'The added term is exactly the mean kinetic energy of the wiggle: a hill at the horizontal, a well at both verticals.'],
];
eqs.forEach(([h, e, t], i) => {
  const y = 2.02 + i * 1.26;
  card(s, 0.62, y, 12.05, 1.1);
  s.addText(h, { x: 0.92, y: y + 0.1, w: 3.1, h: 0.3, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 13, bold: true, color: INK });
  eq(s, e, { x: 0.92, y: y + 0.44, w: 5.6, h: 0.4 });
  body(s, t, { x: 6.75, y: y + 0.16, w: 5.6, h: 0.85, fontSize: 12, color: '46525E', lineSpacing: 15 });
});
body(s, 'Nothing else is small. The whole derivation runs on one expansion parameter, ε = A/ℓ, and the two blocks of terms are separated by exactly one factor of it.',
     { x: 0.62, y: 7.0, w: 12.05, h: 0.4, fontSize: 12, color: GREY });
s.addNotes('The factor one half is the mean of cosine squared. It enters at one place and is not adjustable.');

// ======================================================= 6b Morin, equation of motion
s = p.addSlide(); bg(s, PAPER);
title(s, 'The published solution: the equation of motion',
      'Morin, sol67.pdf. Retrieved after the model had finished deriving and checking, and quoted here by equation number.');
card(s, 0.62, 2.15, 12.05, 1.15);
s.addText('eq. (3)', { x: 0.92, y: 2.3, w: 1.0, h: 0.3, margin: 0, isTextBox: true,
  fontFace: MFONT, fontSize: 11, color: GREY });
eq(s, 'L = ½ m [ ℓ² (dθ/dt)² + (dy/dt)² − 2ℓ (dy/dt)(dθ/dt) sin θ ] − m g ( y + ℓ cos θ )',
   { x: 2.1, y: 2.26, w: 10.3, h: 0.4, fontSize: 13 });
body(s, 'The same Lagrangian the model wrote, term for term.',
     { x: 2.1, y: 2.76, w: 10.3, h: 0.4, fontSize: 12, color: '46525E' });
card(s, 0.62, 3.45, 12.05, 1.15);
s.addText('eq. (4)', { x: 0.92, y: 3.6, w: 1.0, h: 0.3, margin: 0, isTextBox: true,
  fontFace: MFONT, fontSize: 11, color: GREY });
eq(s, 'ℓ (d²θ/dt²)  −  (d²y/dt²) sin θ  =  g sin θ',
   { x: 2.1, y: 3.56, w: 10.3, h: 0.4, fontSize: 15 });
body(s, 'Identical to eq. (15) of the model document. Same cancellation of the pivot velocity, same conclusion that only its acceleration survives.',
     { x: 2.1, y: 4.06, w: 10.3, h: 0.4, fontSize: 12, color: '46525E' });
body(s, 'Up to this point the two derivations are the same calculation. Both start from the Lagrangian, both find that the term in (dy/dt)(dθ/dt) cos θ cancels identically between the two halves of the Euler-Lagrange equation, and both arrive at a pendulum whose gravity has been replaced by g + d²y/dt². The routes part company at the next step.',
     { x: 0.62, y: 4.9, w: 12.05, h: 1.1, fontSize: 14, lineSpacing: 18 });
body(s, 'Quoted from the retrieved sheet by equation number. The intermediate algebra is Morin’s; only the numbered results appear here.',
     { x: 0.62, y: 6.15, w: 12.05, h: 0.4, fontSize: 11.5, color: GREY, italic: true });
s.addNotes('That the two agree here is worth stating: it means the disagreement in method is downstream of the physics, not in it.');


// ============================================================ 6c Morin, the route
s = p.addSlide(); bg(s, PAPER);
title(s, 'The published solution: linearise first',
      'Morin takes the small-angle limit immediately, and works with what is left.');
card(s, 0.62, 2.15, 12.05, 1.1);
s.addText('eq. (6)', { x: 0.92, y: 2.3, w: 1.0, h: 0.3, margin: 0, isTextBox: true,
  fontFace: MFONT, fontSize: 11, color: GREY });
eq(s, 'd²θ/dt²  +  θ ( a ω² cos ωt  −  ω₀² )  =  0',
   { x: 2.1, y: 2.26, w: 6.6, h: 0.4, fontSize: 15 });
body(s, 'with a = A/ℓ and ω₀ = √(g/ℓ). A Mathieu-type equation: linear, with a periodic coefficient.',
     { x: 2.1, y: 2.74, w: 10.3, h: 0.4, fontSize: 12, color: '46525E' });
body(s, 'The angle is then written as a slowly varying envelope carrying a small fast ripple that the drive forces on it. Substituting and keeping what survives over one drive period leaves a harmonic equation for the envelope alone.',
     { x: 0.62, y: 3.45, w: 12.05, h: 0.8, fontSize: 14, lineSpacing: 18 });
card(s, 0.62, 4.3, 5.9, 1.05);
s.addText('eq. (11)', { x: 0.92, y: 4.44, w: 1.1, h: 0.3, margin: 0, isTextBox: true,
  fontFace: MFONT, fontSize: 11, color: GREY });
eq(s, 'd²C/dt²  +  Ω² C  ≈  0', { x: 2.15, y: 4.4, w: 4.2, h: 0.4, fontSize: 14 });
body(s, 'C is the envelope.', { x: 2.15, y: 4.88, w: 4.2, h: 0.32, fontSize: 12, color: '46525E' });
card(s, 6.78, 4.3, 5.9, 1.05);
s.addText('eq. (10)', { x: 7.08, y: 4.44, w: 1.1, h: 0.3, margin: 0, isTextBox: true,
  fontFace: MFONT, fontSize: 11, color: GREY });
eq(s, 'Ω  =  √( a²ω²/2  −  g/ℓ )', { x: 8.3, y: 4.4, w: 4.1, h: 0.4, fontSize: 15 });
body(s, 'the answer, in ten lines.', { x: 8.3, y: 4.88, w: 4.1, h: 0.32, fontSize: 12, color: '46525E' });
body(s, 'The sheet gives the condition as aω > √2 ω₀, and Ω ≈ aω/√2 when aω is much larger than ω₀. Written out, aω > √2 ω₀ is A²ω² > 2 g ℓ: the same threshold the model derived, in different symbols.',
     { x: 0.62, y: 5.5, w: 12.05, h: 0.85, fontSize: 14, lineSpacing: 18 });
body(s, 'This is a complete and correct solution to the question as asked. It is shorter, and it is what a problem sheet should look like.',
     { x: 0.62, y: 6.4, w: 12.05, h: 0.45, fontSize: 13, italic: true, color: RED });
s.addNotes('Nothing here is a criticism of Morin. The question asked for two things and the sheet answers both.');

// ================================================================== 7 result
s = p.addSlide(); bg(s, PAPER);
title(s, 'The result', 'Stability, a frequency, and a basin the problem statement did not ask for.');
const stats = [
  ['A²ω²  >  2 g ℓ', 'Strictly. At equality the quartic term is negative and it still falls.', INK],
  ['Ω  =  √( A²ω²/2ℓ²  −  g/ℓ )', 'The frequency of the back and forth motion. For Aω much larger than √(gℓ) it is Aω / √2 ℓ.', RED],
  ['|θ|  <  arccos( 2gℓ / A²ω² )', 'Released outside this angle it leaves the well. The barrier opens from zero at threshold toward ninety degrees.', GREEN],
];
stats.forEach(([v, t, c], i) => {
  const y = 2.05 + i * 1.24;
  s.addText(v, { x: 0.62, y, w: 6.1, h: 0.5, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 23, bold: true, color: c });
  body(s, t, { x: 0.62, y: y + 0.52, w: 6.1, h: 0.64, fontSize: 12.5, color: '46525E', lineSpacing: 15 });
});
card(s, 7.2, 2.0, 5.48, 3.65);
s.addText('Error of the averaged results, measured', { x: 7.5, y: 2.18, w: 4.9, h: 0.34,
  margin: 0, isTextBox: true, fontFace: HFONT, fontSize: 14, bold: true, color: INK });
const errs = [
  ['Ω, as a nonlinear period', 'N3', '0.75 ε²'],
  ['Ω, as a Floquet phase', 'N8', '0.72 ε²'],
  ['threshold', 'N4', '0.44 ε²'],
];
errs.forEach(([a, b, c], i) => {
  const y = 2.7 + i * 0.52;
  body(s, a, { x: 7.5, y, w: 3.0, h: 0.34, fontSize: 12.5 });
  s.addText(b, { x: 10.5, y: y + 0.03, w: 0.6, h: 0.3, margin: 0, isTextBox: true,
    fontFace: MFONT, fontSize: 11, color: GREY });
  s.addText(c, { x: 11.1, y, w: 1.3, h: 0.34, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 14, bold: true, color: RED });
});
body(s, 'At A/ℓ = 0.05 all three are below a fifth of a percent. At A/ℓ = 0.3 the threshold is off by two percent.\n\nThe sign of the frequency correction is not uniform: positive far above threshold, negative close to it, crossing zero where 2gℓ/A²ω² is about 0.7. It has to, or N4 and N8 would contradict each other.',
     { x: 7.5, y: 4.35, w: 4.9, h: 1.2, fontSize: 12, color: '46525E', lineSpacing: 15 });
body(s, 'A realistic demonstration: ℓ = 0.10 m, A = 5 mm, a jigsaw at 50 Hz. Then Aω = 1.57 m/s against √(2gℓ) = 1.40, and the slow wobble has a period of 1.3 s against a drive period of 20 ms.',
     { x: 0.62, y: 5.95, w: 12.05, h: 0.9, fontSize: 13 });
s.addNotes('The mechanism in one line: the drive and the wiggle it produces are in phase, so the product of two quantities that each average to zero does not.');

// =================================================== 7b the model, stability
s = p.addSlide(); bg(s, PAPER);
title(s, 'What the effective potential adds',
      'One function of the angle, differentiated twice, answers four questions at once.');
card(s, 0.62, 2.1, 12.05, 1.0);
s.addText('stationary points', { x: 0.92, y: 2.24, w: 2.3, h: 0.3, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 12.5, bold: true, color: INK });
eq(s, 'dW/dθ  =  sin θ [ − g/ℓ  +  (A²ω²/2ℓ²) cos θ ]  =  0',
   { x: 3.5, y: 2.2, w: 8.9, h: 0.4, fontSize: 15 });
body(s, 'θ = 0, θ = π, and a third root cos θ = 2gℓ/A²ω² whenever that is below one.',
     { x: 3.5, y: 2.68, w: 8.9, h: 0.35, fontSize: 12, color: '46525E' });
const rows = [
  ['inverted', 'W″(0)  =  − g/ℓ  +  A²ω²/2ℓ²', 'A minimum exactly when A²ω² > 2gℓ. This is the threshold, and it is a second derivative rather than a stability tongue.', INK],
  ['hanging', 'W″(π)  =  g/ℓ  +  A²ω²/2ℓ²', 'Positive always. Shaking never destabilises the hanging position, and stiffens it. The same calculation, no extra work.', INK],
  ['the barrier', 'W″(θc)  <  0', 'A maximum, so it bounds the well. The oscillation the problem asks about exists only inside it.', GREEN],
  ['at threshold', 'quartic coefficient  =  − ω₀²/8', 'Negative, so at equality the inverted position is still a maximum and the inequality is strict. A linear analysis cannot see this.', RED],
];
rows.forEach(([h, e, t, c], i) => {
  const y = 3.3 + i * 0.93;
  s.addText(h, { x: 0.62, y, w: 1.6, h: 0.3, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 13, bold: true, color: c });
  eq(s, e, { x: 2.3, y: y - 0.04, w: 4.4, h: 0.38, fontSize: 14, color: c });
  body(s, t, { x: 7.0, y: y - 0.04, w: 5.65, h: 0.85, fontSize: 12, color: '46525E', lineSpacing: 15 });
});
body(s, 'None of this was asked for. It falls out because the nonlinearity was kept, and it is the whole of the difference between the two routes.',
     { x: 0.62, y: 7.02, w: 12.05, h: 0.4, fontSize: 12.5, color: GREY });
s.addNotes('Four answers from one function. That is the argument for paying the extra algebra.');

// ============================================================ 8 verification
s = p.addSlide(); bg(s, PAPER);
title(s, 'Verification that can fail',
      'Eight checks, each also run against a deliberately wrong version of the claim.');
const checks = [
  ['N1, N2', 'The equation of motion, symbolically from the geometry, and again against Newton with a constraint force and no Lagrangian.'],
  ['N3, N7', 'The period measured on the exact nonlinear equation, and the amplitude correction tested on the bare Duffing equation.'],
  ['N4, N8', 'The threshold and the frequency recomputed from the Floquet monodromy matrix, with no averaging anywhere.'],
  ['N5, N6', 'The barrier angle by bisection on the exact equation, and the envelope of the fast ripple.'],
];
checks.forEach(([h, t], i) => {
  const y = 2.05 + i * 0.72;
  s.addText(h, { x: 0.62, y, w: 1.3, h: 0.3, margin: 0, isTextBox: true,
    fontFace: MFONT, fontSize: 13, bold: true, color: RED });
  body(s, t, { x: 2.05, y: y - 0.02, w: 10.6, h: 0.66, fontSize: 12.5, lineSpacing: 15 });
});
card(s, 0.62, 5.0, 5.9, 1.15);
s.addText('Convergence, not a single tolerance', { x: 0.92, y: 5.13, w: 5.3, h: 0.3, margin: 0,
  isTextBox: true, fontFace: HFONT, fontSize: 13, bold: true, color: INK });
s.addText('N3 order 1.97-2.00    N8 order 2.00    N7 order 4.00\nN4  Gc/(e^2/2) = 0.999932  at  e = 0.0125',
  { x: 0.92, y: 5.47, w: 5.3, h: 0.55, margin: 0, isTextBox: true, fontFace: MFONT,
    fontSize: 10, color: '46525E', lineSpacing: 14 });
card(s, 6.78, 5.0, 5.9, 1.15);
s.addText('Mutants rejected', { x: 7.08, y: 5.13, w: 5.3, h: 0.3, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 13, bold: true, color: INK });
s.addText('A factor of two, a sign flip, a dropped sine: rejected at 33 to 99 per cent, against 0.02 per cent for the derived form.',
  { x: 7.08, y: 5.47, w: 5.3, h: 0.55, margin: 0, isTextBox: true, fontFace: BFONT,
    fontSize: 11.5, color: '46525E', lineSpacing: 14 });
card(s, 0.62, 6.32, 12.05, 0.9, DEEP);
s.addText('N2 failed on its first run, and the failure is in the document before the revision.',
  { x: 0.95, y: 6.44, w: 11.4, h: 0.3, margin: 0, isTextBox: true, fontFace: HFONT,
    fontSize: 13.5, bold: true, color: PAPER });
s.addText('Lyapunov divergence below threshold, not a disagreement between the two formulations. What changed was the check, and the document says so.',
  { x: 0.95, y: 6.77, w: 11.4, h: 0.3, margin: 0, isTextBox: true, fontFace: BFONT,
    fontSize: 11.5, color: 'C9D4E2' });
s.addNotes('A check that cannot reject a wrong version is reported as vacuous rather than as a pass.');

// =============================================================== 9 vs Morin
s = p.addSlide(); bg(s, PAPER);
title(s, 'How this differs from Morin',
      'Same equation of motion, same frequency, different route and a different amount of information.');
card(s, 0.62, 2.1, 5.9, 2.95);
s.addText('Morin, sol67.pdf', { x: 0.95, y: 2.28, w: 4.5, h: 0.34, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 17, bold: true, color: GREY });
body(s, 'Linearises first, in the small angle. Works with the resulting Mathieu-type equation and an envelope ansatz for the slow amplitude. Reaches the frequency in about ten lines.\n\nEq. (4) is the equation of motion, eq. (10) is the frequency.',
     { x: 0.95, y: 2.72, w: 5.25, h: 2.1, fontSize: 13, lineSpacing: 17 });
card(s, 6.78, 2.1, 5.9, 2.95);
s.addText('This derivation', { x: 7.11, y: 2.28, w: 4.5, h: 0.34, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 17, bold: true, color: INK });
body(s, 'Keeps the sine. Splits the motion in two timescales, solves the fast part, averages, and reads off an effective potential.\n\nCosts more algebra. Returns the barrier angle, the hanging position from the same calculation, the strict inequality at threshold, and the amplitude dependence of the period.',
     { x: 7.11, y: 2.72, w: 5.25, h: 2.1, fontSize: 13, lineSpacing: 17 });
body(s, 'The agreement was checked after the fact, not built in: eq. (4) of the solution sheet is eq. (15) here, and eq. (10) is eq. (41) here.',
     { x: 0.62, y: 5.3, w: 12.05, h: 0.45, fontSize: 14, color: RED });
body(s, 'Assumptions, each declared where it is made: A much smaller than ℓ; the two-timescale split with a zero-mean fast part; the slow angle held fixed across one drive period; the sine truncated at first order in the fast part; and the idealisations the statement itself supplies, massless rigid stick, point mass, no friction, planar motion, exactly vertical sinusoidal drive.',
     { x: 0.62, y: 5.8, w: 12.05, h: 1.2, fontSize: 13, color: '46525E', lineSpacing: 16 });
s.addNotes('Nothing was assumed that the problem did not already supply, except the averaging itself, whose error is measured rather than asserted.');

// ================================================================= 10 audit
s = p.addSlide(); bg(s, PAPER);
title(s, 'What the audit did', 'Verdict ACCEPT-WITH-FIXES. Two findings, both minor, both accepted without rebuttal.');
body(s, 'F1.1   The order-counting table claimed one term was negligible near threshold. It is not: at the boundary the two are the same size. The error was in the justification and not in a step, and acting on it would have removed gravity from the averaged equation and left no threshold at all.',
     { x: 0.62, y: 2.1, w: 12.05, h: 1.05, fontSize: 14, lineSpacing: 18 });
body(s, 'F1.2   Two standard results were used without saying where they came from. Answered by deriving both rather than labelling them, which removes the recall from the chain instead of annotating it.',
     { x: 0.62, y: 3.22, w: 12.05, h: 0.85, fontSize: 14, lineSpacing: 18 });
card(s, 0.62, 4.3, 5.9, 2.3, DEEP);
s.addText('The auditor reported a number its own code does not produce.',
  { x: 0.95, y: 4.5, w: 5.3, h: 0.6, margin: 0, isTextBox: true, fontFace: HFONT,
    fontSize: 15, bold: true, color: PAPER });
s.addText('Run verbatim, the script in its pass 6 prints 4.2867, not 4.2764, and five integrators agree. Its conclusion survives; the sign of the deviation does not. The report is committed as written, with the correction appended.',
  { x: 0.95, y: 5.18, w: 5.3, h: 1.2, margin: 0, isTextBox: true, fontFace: BFONT,
    fontSize: 12, color: 'C9D4E2', lineSpacing: 15 });
card(s, 6.78, 4.3, 5.9, 2.3);
s.addText('Its method was better than mine, and was adopted.',
  { x: 7.11, y: 4.5, w: 5.3, h: 0.6, margin: 0, isTextBox: true, fontFace: HFONT,
    fontSize: 15, bold: true, color: GREEN });
body(s, 'Reading the frequency off the Floquet phase needs no averaging and no curve fitting. It became check N8, and it produced the strongest evidence in the document: the frequency vanishes exactly where N4 puts the boundary.',
  { x: 7.11, y: 5.18, w: 5.3, h: 1.2, fontSize: 12, color: '46525E', lineSpacing: 15 });
s.addNotes('The one disagreement went the other way from the usual worry: the solver contested the audit, not a finding.');

// ==================================================== 11 exploration, returned
s = p.addSlide(); bg(s, PAPER);
title(s, 'The exploration step: what came back',
      'Sent to a third model with the final result, the risk register and the sources. It returned a research proposal: nine directions, fifteen references from 2022 to 2025.');
const groups = [
  ['Inside the problem', 'Nonlinear dynamics and long-term stability. The four items here are the open questions of the original document, made concrete.', RED],
  ['More physics in the model', 'Thermal noise and damping, stochastic thermodynamics, a heat-engine framing, viscous and active fluids.', INK],
  ['The same mathematics elsewhere', 'Paul traps, Josephson junctions, shaken optical lattices, quantum Floquet engineering, driven crystals, gravitational waves.', INK],
  ['Out of physics entirely', 'Vibrational control: legged locomotion, spacecraft attitude, balancing robots. Stabilising an unstable state with a zero-mean input.', GREEN],
];
groups.forEach(([h, t, c], i) => {
  const y = 2.45 + i * 1.0;
  card(s, 0.62, y, 12.05, 0.86);
  s.addText(h, { x: 0.92, y: y + 0.1, w: 3.5, h: 0.3, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 14, bold: true, color: c });
  body(s, t, { x: 4.6, y: y + 0.1, w: 7.75, h: 0.64, fontSize: 12.5, lineSpacing: 15 });
});
card(s, 0.62, 6.5, 12.05, 0.85, DEEP);
s.addText('It did not return the format the template asks for.',
  { x: 0.95, y: 6.6, w: 11.4, h: 0.28, margin: 0, isTextBox: true, fontFace: HFONT,
    fontSize: 13, bold: true, color: PAPER });
s.addText('No A/B/C/D categories, no per-branch difficulty, prerequisites, first step or expected obstruction, and no YAML block. The queue in index.yaml is still empty, and the fifteen citations carry DOIs but none has been checked, so every one is unverified.',
  { x: 0.95, y: 6.9, w: 11.4, h: 0.35, margin: 0, isTextBox: true, fontFace: BFONT,
    fontSize: 11.5, color: 'C9D4E2' });
s.addNotes('Good material, wrong shape. Converting it into queued branches is a small job and has not been done.');

// ================================================== 12 exploration, open items
s = p.addSlide(); bg(s, PAPER);
title(s, 'The four that close the original open questions',
      'Direction nine of the proposal is the risk register turned into work. These are cheap, and the first two constrain each other.');
const items = [
  ['Second-order threshold', 'The numerics give a threshold correction of −0.4374 in units of ε², which is −7/16 to the precision available. Derive it symbolically, by second-order averaging or Hill perturbation theory. The proposal points at an effective-Lagrangian method taken to high order in ω₀/ω.'],
  ['Where the sign flips', 'The frequency correction is positive far above threshold and negative near it. The crossing was measured at one value of ε only. The same second-order calculation gives it in closed form, and the two must agree.'],
  ['The basin, properly', 'Replace the finite-window escape criterion with a stroboscopic map at the drive period, and locate the boundary as the stable manifold of the period-one saddle.'],
  ['How long is "stays up"', 'The averaged system is conservative and predicts forever. The exact one is not. Nekhoroshev-type estimates for escape near the separatrix, and the upper instability tongues at larger ε.'],
];
items.forEach(([h, t], i) => {
  const y = 2.35 + i * 1.2;
  chip(s, 0.62, y + 0.02, String(i + 1), i < 2 ? RED : INK);
  s.addText(h, { x: 1.3, y, w: 2.9, h: 0.34, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 14, bold: true, color: INK });
  body(s, t, { x: 4.35, y: y - 0.02, w: 8.3, h: 1.08, fontSize: 12.5, lineSpacing: 16 });
});
body(s, 'Each already has a numerical counterpart in assets/code, so the symbolic result has something to fail against the moment it arrives.',
     { x: 0.62, y: 7.05, w: 12.05, h: 0.4, fontSize: 12, color: GREY });
s.addNotes('This is the immediately actionable part: no new physics, only the algebra the first round declined to do.');

// ================================================= 13 exploration, elsewhere
s = p.addSlide(); bg(s, PAPER);
title(s, 'Where the same mechanism already lives',
      'The correspondences the proposal names, each precise enough to check. None of its citations has been verified.');
const conn = [
  ['Paul trap', 'A charged particle in a quadrupole radio-frequency trap obeys the same Mathieu equation as the linearised pendulum. The second-order Floquet correction found here is a trap-design precision improvement.'],
  ['Josephson junction', 'A junction coupled to a nanomagnet under periodic drive shows Kapitza effects: the phase obeys a driven pendulum equation, and the zero-voltage state can be stabilised parametrically.'],
  ['Shaken optical lattice', 'Periodic shaking renormalises the tunnelling to J times a Bessel function of the drive, the same dressing by a fast drive. This is the working platform for Floquet topological phases.'],
  ['Quantum Kapitza', 'The dynamically generated well supports bound states that do not exist without shaking, an elementary case of Floquet engineering.'],
  ['Stochastic drive', 'A vertical stick can be balanced by coloured noise rather than a periodic drive, which moves the mechanism outside the periodic setting entirely.'],
];
conn.forEach(([h, t], i) => {
  const y = 2.4 + i * 0.9;
  s.addText(h, { x: 0.62, y, w: 2.9, h: 0.3, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 14, bold: true, color: i === 4 ? GREEN : INK });
  body(s, t, { x: 3.7, y: y - 0.02, w: 8.95, h: 0.8, fontSize: 12.5, lineSpacing: 15 });
});
card(s, 0.62, 6.95, 12.05, 0.5, LIGHT);
s.addText('Category D of the template exists because a result that turns up in four languages is harder to have got wrong in one of them.',
  { x: 0.95, y: 7.04, w: 11.4, h: 0.3, margin: 0, isTextBox: true, fontFace: BFONT,
    fontSize: 12, italic: true, color: '46525E' });
s.addNotes('Under the conventions every one of these citations is unverified until somebody opens it. That is recorded, not glossed.');

// ================================================================== 14 close
s = p.addSlide(); bg(s, DEEP);
s.addText('Where it stands', { x: 0.85, y: 0.8, w: 8, h: 0.7, margin: 0, isTextBox: true,
  fontFace: HFONT, fontSize: 34, bold: true, color: PAPER });
const close = [
  ['Closed', 'One round, verdict ACCEPT-WITH-FIXES, thirteen of fourteen release gates pass.', GREEN],
  ['The one failure', 'Seven overfull boxes in the typesetting, recorded rather than quietly fixed.', GREEN],
  ['Not measured', 'No blind solve, no perturbation test, and answer-2 was never itself audited.', RED],
  ['Inside the loop', 'The answer key was retrieved during round one, so it cannot also validate what came after it.', RED],
  ['Queued', 'Nine directions returned, four of them immediately actionable. None converted into index entries yet.', RED],
];
close.forEach(([h, t, c], i) => {
  const y = 1.85 + i * 0.94;
  chip(s, 0.85, y + 0.03, String(i + 1), c);
  s.addText(h, { x: 1.55, y, w: 2.8, h: 0.34, margin: 0, isTextBox: true,
    fontFace: HFONT, fontSize: 16, bold: true, color: PAPER });
  s.addText(t, { x: 4.5, y: y + 0.01, w: 8.1, h: 0.7, margin: 0, isTextBox: true,
    valign: 'top', fontFace: BFONT, fontSize: 13.5, color: 'A9B6C6', lineSpacing: 17 });
});
s.addText('The record is the point. Every prompt, answer, audit, script and output is in the repository, and the parts that were not done say so.',
  { x: 0.85, y: 6.65, w: 11.6, h: 0.5, margin: 0, isTextBox: true, fontFace: BFONT,
    fontSize: 14, italic: true, color: '8FA3BC' });
s.addNotes('The failures that are recorded are worth as much as the gates that pass.');

p.writeFile({ fileName: 'P002-workflow.pptx' }).then(f => console.log('wrote', f));
