#!/usr/bin/env node
/**
 * build_revision.js — đề cương dạng "REVISION" cho học sinh yếu:
 * cụm từ, từ vựng, viết lại với cụm từ, ngữ pháp theo Level 1 → 2 (tips) → 3 (công thức + các bước).
 *
 *   node build_revision.js <content.json> <output.docx>
 *
 * Cấu trúc JSON: xem references/revision-schema.md. Định dạng chữ: **đậm**, __gạch chân__, *nghiêng*.
 */
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, AlignmentType, WidthType,
  BorderStyle, ShadingType, TabStopType, LeaderType, PageNumber, Footer,
} = require("docx");

const [, , inPath, outPath] = process.argv;
const data = JSON.parse(fs.readFileSync(inPath, "utf8"));
const FONT = data.font || "Times New Roman";
const SIZE = (data.font_size || 12) * 2;
const ACCENT = data.accent_color || "7B2D26";
const LIGHT = data.light_color || "F5E9DC";
const BORDER = data.border_color || "B9967E";
const MARGIN = data.page_margin ?? 720;
const W = data.content_width ?? (11906 - 2 * MARGIN);

function runs(text, base = {}) {
  const out = []; const re = /(_{3,}|\*\*[^*]+\*\*|__[^_]+__|\*[^*]+\*)/g;
  let last = 0, m; const s = String(text ?? "");
  while ((m = re.exec(s))) {
    if (m.index > last) out.push(new TextRun({ text: s.slice(last, m.index), ...base }));
    const t = m[0];
    if (/^_{3,}$/.test(t)) out.push(new TextRun({ text: t, ...base }));
    else if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), ...base, bold: true }));
    else if (t.startsWith("__")) out.push(new TextRun({ text: t.slice(2, -2), ...base, underline: {} }));
    else out.push(new TextRun({ text: t.slice(1, -1), ...base, italics: true }));
    last = m.index + t.length;
  }
  if (last < s.length) out.push(new TextRun({ text: s.slice(last), ...base }));
  return out;
}
const P = (t, o = {}, b = {}) => new Paragraph({ children: runs(t, b), spacing: { after: 40 }, ...o });
const label = (t) => P(t, { spacing: { before: 140, after: 60 }, keepNext: true }, { bold: true, color: ACCENT });
const dotLine = (prefix) => new Paragraph({ indent: { left: 360 }, spacing: { after: 80 },
  tabStops: [{ type: TabStopType.RIGHT, position: W, leader: LeaderType.DOT }],
  children: [...runs(prefix), new TextRun("\t")] });

const bd = { style: BorderStyle.SINGLE, size: 4, color: BORDER };
function box(paras, fill = LIGHT) {
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA },
      borders: { top: bd, bottom: bd, left: bd, right: bd },
      shading: { type: ShadingType.CLEAR, color: "auto", fill },
      margins: { top: 80, bottom: 80, left: 140, right: 140 }, children: paras })] })] });
}
function options(opts) {
  const L = ["A", "B", "C", "D"]; const q = Math.round(W / 4);
  const long = Math.max(...opts.map((o) => o.length)) > 22;
  if (long) return opts.map((o, i) => P(`${L[i]}. ${o}`, { indent: { left: 360 }, spacing: { after: i === 3 ? 80 : 0 } }));
  return [new Paragraph({ indent: { left: 360 }, spacing: { after: 80 },
    tabStops: [1, 2, 3].map((k) => ({ type: TabStopType.LEFT, position: q * k })),
    children: opts.flatMap((o, i) => [...(i ? [new TextRun("\t")] : []), ...runs(`${L[i]}. ${o}`)]) })];
}

const children = [];
const key = []; // {unit, lines: []}
children.push(P(`**${data.title || "REVISION FOR THE FIRST TERM TEST"}**`, { alignment: AlignmentType.CENTER, spacing: { after: 40 } }, { size: 32, color: ACCENT }));
if (data.subtitle) children.push(P(data.subtitle, { alignment: AlignmentType.CENTER, spacing: { after: 120 } }, { italics: true }));
children.push(new Paragraph({ spacing: { after: 160 },
  tabStops: [{ type: TabStopType.LEFT, position: 5200 }, { type: TabStopType.RIGHT, position: W, leader: LeaderType.DOT }],
  children: [new TextRun("Họ và tên: ................................................"), new TextRun("\tLớp: "), new TextRun("\t")] }));

data.units.forEach((u) => {
  const K = { unit: u.title, lines: [] };
  children.push(new Paragraph({ spacing: { before: 240, after: 120 }, keepNext: true,
    shading: { type: ShadingType.CLEAR, color: "auto", fill: ACCENT },
    children: [new TextRun({ text: u.title, bold: true, size: 28, color: "FFFFFF" })] }));
  u.sections.forEach((s) => {
    if (s.type === "list") {
      children.push(label(s.label));
      s.items.forEach((it, i) => children.push(P(`${i + 1}. ${it}`, { indent: { left: 360, hanging: 360 } })));
    } else if (s.type === "paraphrase") {
      children.push(label(s.label));
      s.items.forEach((it, i) => {
        children.push(P(`**${i + 1}. ${it.pattern}**`, { spacing: { before: 80, after: 40 }, keepNext: true }));
        (it.examples || []).forEach((ex) => {
          children.push(P(ex.q, { indent: { left: 360 }, keepNext: true }));
          children.push(dotLine(`→ ${ex.prompt} `));
          K.lines.push(`${it.pattern.replace(/\*/g, "")}: ${ex.answer}`);
        });
      });
    } else if (s.type === "grammar") {
      children.push(P(`**${s.title}**`, { spacing: { before: 200, after: 60 }, keepNext: true,
        border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: ACCENT, space: 1 } } }, { size: 26, color: ACCENT }));
      if (s.intro?.length) children.push(box(s.intro.map((t) => P(t))));
      s.levels.forEach((lv) => {
        children.push(P(`__${lv.label}__`, { spacing: { before: 140, after: 60 }, keepNext: true }, { bold: true }));
        const boxed = [];
        if (lv.formula?.length) lv.formula.forEach((t) => boxed.push(P(t, {}, {})));
        if (lv.steps?.length) lv.steps.forEach((t) => boxed.push(P(t)));
        if (lv.tips?.length) { boxed.push(new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: "*Tips:", bold: true, color: ACCENT })] })); lv.tips.forEach((t) => boxed.push(P(`• ${t}`, { indent: { left: 360, hanging: 200 } }))); }
        if (boxed.length) children.push(box(boxed));
        let n = 0;
        lv.questions.forEach((q) => {
          n++;
          children.push(P(`${n}. ${q.q}`, { spacing: { before: 60, after: 20 }, keepNext: true }));
          if (q.options) children.push(...options(q.options));
          else children.push(dotLine(`→ ${q.prompt || ""} `));
          K.lines.push(`${s.title.replace(/\*/g, "")} – ${lv.label.replace(/:$/, "")} – câu ${n}: ${q.answer}`);
        });
      });
    }
  });
  key.push(K);
});

if (data.answer_key !== false) {
  children.push(new Paragraph({ pageBreakBefore: true, spacing: { after: 120 },
    shading: { type: ShadingType.CLEAR, color: "auto", fill: ACCENT },
    children: [new TextRun({ text: "ANSWER KEY (ĐÁP ÁN)", bold: true, size: 28, color: "FFFFFF" })] }));
  key.forEach((k) => {
    children.push(label(k.unit));
    k.lines.forEach((l) => children.push(P(l, { indent: { left: 360 } })));
  });
}

const doc = new Document({
  styles: { default: { document: { run: { font: FONT, size: SIZE } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN, footer: 528 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "808080" })] })] }) },
    children }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(outPath, b); console.log(`Wrote ${outPath}`); });
