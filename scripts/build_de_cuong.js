#!/usr/bin/env node
/**
 * build_de_cuong.js — dựng file .docx đề cương ôn tập từ một file JSON nội dung.
 *
 * Cách dùng:
 *   node build_de_cuong.js <content.json> <output.docx>
 *
 * Cấu trúc JSON: xem references/json-schema.md
 * Định dạng chữ trong mọi chuỗi: **đậm**, __gạch chân__, *nghiêng*
 */
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  AlignmentType, WidthType, BorderStyle, ShadingType, TabStopType,
  LeaderType, HeadingLevel, PageNumber, Footer, Header, LevelFormat,
  PageBreak,
} = require("docx");

const [, , inPath, outPath] = process.argv;
if (!inPath || !outPath) {
  console.error("Usage: node build_de_cuong.js <content.json> <output.docx>");
  process.exit(1);
}
const data = JSON.parse(fs.readFileSync(inPath, "utf8"));

// ---------- page geometry (A4, lề 2 cm) ----------
const PAGE_W = 11906, PAGE_H = 16838;
const MARGIN = data.page_margin ?? 1134;               // lề (DXA), 720 = 1,27 cm
const CONTENT_W = data.content_width ?? (PAGE_W - 2 * 1134); // bề rộng bảng / dòng chấm
const BREAKS = data.page_breaks !== false;            // false = không ngắt trang giữa các phần
const FONT = data.font || "Times New Roman";
const SIZE = (data.font_size || 12) * 2;
const ACCENT = data.accent_color || "7B2D26";
const LIGHT = data.light_color || "F5E9DC";
const BORDER = data.border_color || "B9967E";

// ---------- inline markup: **bold** __underline__ *italic* ----------
function runs(text, base = {}) {
  const out = [];
  // _{3,} = chỗ trống (in nguyên), phải đứng trước __gạch chân__
  const re = /(_{3,}|\*\*[^*]+\*\*|__[^_]+__|\*[^*]+\*)/g;
  let last = 0, m;
  const s = String(text ?? "");
  while ((m = re.exec(s))) {
    if (m.index > last) out.push(new TextRun({ text: s.slice(last, m.index), ...base }));
    const tok = m[0];
    if (/^_{3,}$/.test(tok)) out.push(new TextRun({ text: tok, ...base }));
    else if (tok.startsWith("**")) out.push(new TextRun({ text: tok.slice(2, -2), ...base, bold: true }));
    else if (tok.startsWith("__")) out.push(new TextRun({ text: tok.slice(2, -2), ...base, underline: {} }));
    else out.push(new TextRun({ text: tok.slice(1, -1), ...base, italics: true }));
    last = m.index + tok.length;
  }
  if (last < s.length) out.push(new TextRun({ text: s.slice(last), ...base }));
  return out;
}
const P = (text, opts = {}, base = {}) =>
  new Paragraph({ children: runs(text, base), spacing: { after: 60 }, ...opts });

// ---------- headings ----------
const partHeading = (text, pageBreakBefore = false) => new Paragraph({
  heading: HeadingLevel.HEADING_1, pageBreakBefore,
  children: [new TextRun({ text, color: "FFFFFF" })],
  shading: { type: ShadingType.CLEAR, color: "auto", fill: ACCENT },
});
const sectionHeading = (text) => new Paragraph({
  heading: HeadingLevel.HEADING_2,
  children: runs(text, { color: ACCENT }),
  border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: ACCENT, space: 1 } },
});
const subHeading = (text) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(text) });

// ---------- tables ----------
const border = { style: BorderStyle.SINGLE, size: 4, color: BORDER };
const borders = { top: border, bottom: border, left: border, right: border };
function cell(text, width, { header = false, center = false } = {}) {
  return new TableCell({
    borders,
    width: { size: width, type: WidthType.DXA },
    shading: header ? { type: ShadingType.CLEAR, color: "auto", fill: LIGHT } : undefined,
    margins: { top: 50, bottom: 50, left: 100, right: 100 },
    children: [new Paragraph({
      alignment: center || header ? AlignmentType.CENTER : AlignmentType.LEFT,
      children: runs(text, header ? { bold: true } : {}),
    })],
  });
}
function table(headers, rows, widths) {
  const total = widths.reduce((a, b) => a + b, 0);
  return new Table({
    width: { size: total, type: WidthType.DXA },
    columnWidths: widths,
    rows: [
      new TableRow({ tableHeader: true, children: headers.map((h, i) => cell(h, widths[i], { header: true })) }),
      ...rows.map((r) => new TableRow({ children: r.map((c, i) => cell(c, widths[i], { center: i === 0 })) })),
    ],
  });
}

// ---------- vocabulary ----------
function vocabTable(words) {
  const hasIpa = words.some((w) => w.ipa);
  const hasEx = words.some((w) => w.example);
  const headers = ["STT", "Từ vựng (từ loại)"];
  if (hasIpa) headers.push("Phiên âm");
  headers.push("Nghĩa tiếng Việt");
  if (hasEx) headers.push("Ví dụ");
  let widths;
  if (hasIpa && hasEx) widths = [600, 2300, 1700, 2000, 3038];
  else if (hasIpa) widths = [700, 3200, 2400, 3338];
  else if (hasEx) widths = [700, 2700, 2600, 3638];
  else widths = [800, 4000, 4838];
  const rows = words.map((w, i) => {
    const r = [String(i + 1), `**${w.word}** (${w.pos})`];
    if (hasIpa) r.push(w.ipa || "");
    r.push(w.meaning);
    if (hasEx) r.push(w.example ? `*${w.example}*` : "");
    return r;
  });
  return table(headers, rows, widths);
}
function phraseTable(items) {
  const hasEx = items.some((x) => x.example);
  const headers = ["STT", "Cụm từ", "Nghĩa tiếng Việt"];
  if (hasEx) headers.push("Ví dụ");
  const widths = hasEx ? [600, 3000, 2600, 3438] : [800, 4200, 4638];
  const rows = items.map((x, i) => {
    const r = [String(i + 1), `**${x.phrase}**`, x.meaning];
    if (hasEx) r.push(x.example ? `*${x.example}*` : "");
    return r;
  });
  return table(headers, rows, widths);
}

// ---------- grammar ----------
function bullets(list, ref = "bullets") {
  return (list || []).map((t) => new Paragraph({ numbering: { reference: ref, level: 0 }, children: runs(t), spacing: { after: 40 } }));
}
function grammarBlock(g, idx) {
  const out = [sectionHeading(`${toRoman(idx + 1)}. ${g.title}`)];
  if ((g.form && g.form.length) || g.form_table) {
    out.push(subHeading("1. Cấu trúc (Form)"));
    if (g.form_table) {
      const t = g.form_table;
      const n = t.headers.length;
      const w = Math.floor(CONTENT_W / n);
      const widths = Array(n).fill(w); widths[n - 1] += CONTENT_W - w * n;
      out.push(table(t.headers, t.rows, widths));
    }
    out.push(...bullets(g.form));
  }
  if (g.usage && g.usage.length) {
    out.push(subHeading("2. Cách dùng (Usage)"));
    g.usage.forEach((u) => {
      out.push(new Paragraph({ numbering: { reference: "bullets", level: 0 }, children: runs(u.text), spacing: { after: 20 } }));
      if (u.example) out.push(P(u.example.includes('*') ? `Ví dụ: ${u.example}` : `Ví dụ: *${u.example}*`, { indent: { left: 720 } }));
    });
  }
  if (g.signals && g.signals.length) {
    out.push(subHeading("3. Dấu hiệu nhận biết"));
    out.push(P(g.signals.join(", ")));
  }
  if (g.notes && g.notes.length) {
    out.push(subHeading(`${g.signals && g.signals.length ? 4 : 3}. Lưu ý`));
    out.push(...bullets(g.notes, "notes"));
  }
  return out;
}

// ---------- exercises ----------
const LETTERS = ["A", "B", "C", "D"];
function optionParas(options, label) {
  const opts = options.map((o, i) => `${LETTERS[i]}. ${o}`);
  const maxLen = Math.max(...options.map((o) => o.replace(/\*|_/g, "").length));
  const indent = { left: 360 };
  if (maxLen <= 15) {
    const q = CONTENT_W / 4;
    // label (khi câu không có đề, ví dụ phát âm): in số câu ngay đầu dòng phương án
    const lead = label ? [new TextRun({ text: label, bold: true })] : [];
    return [new Paragraph({
      indent: label ? { left: 560, hanging: 560 } : indent, spacing: { after: 80 },
      tabStops: [0, 1, 2, 3].map((k) => ({ type: TabStopType.LEFT, position: k === 0 ? 560 : Math.round(q * k) })).slice(label ? 0 : 1),
      children: [...lead, ...opts.flatMap((o, i) => (i || label ? [new TextRun({ text: "\t" }), ...runs(o)] : runs(o)))],
    })];
  }
  if (maxLen <= 40) {
    const half = Math.round(CONTENT_W / 2);
    return [0, 2].map((k) => new Paragraph({
      indent, spacing: { after: k ? 80 : 0 },
      tabStops: [{ type: TabStopType.LEFT, position: half }],
      children: [...runs(opts[k]), new TextRun({ text: "\t" }), ...runs(opts[k + 1])],
    }));
  }
  return opts.map((o, i) => new Paragraph({ indent, spacing: { after: i === 3 ? 80 : 0 }, children: runs(o) }));
}
const answerLine = (prefix = "→ ") => new Paragraph({
  indent: { left: 360 }, spacing: { after: 100 },
  tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_W, leader: LeaderType.DOT }],
  children: [new TextRun({ text: prefix }), new TextRun({ text: "\t" })],
});

let qCounter = 0;
let KEY_GROUP = null; // nhóm đáp án (vd. UNIT 4) khi có bài tập theo từng unit
const answerKey = [];
function exerciseBlock(ex, exIdx) {
  const out = [];
  out.push(new Paragraph({
    spacing: { before: 200, after: 80 }, keepNext: true,
    children: [
      new TextRun({ text: `Exercise ${exIdx}. `, bold: true, color: ACCENT }),
      ...runs(ex.instruction, { bold: true }),
    ],
  }));
  if (ex.passage) {
    let passage = String(ex.passage);
    // Đánh số lại chỗ trống (1), (2)… trong bài đọc cho khớp số câu toàn bài.
    if (ex.numbering !== "local" && (ex.items || []).some((it) => it.blank_only)) {
      const start = qCounter;
      passage = passage.replace(/\((\d+)\)(\s*_{3,})/g, (_, k, rest) => `(${start + Number(k)})${rest}`);
    }
    passage.split(/\n+/).forEach((para) =>
      out.push(P(para, { alignment: AlignmentType.JUSTIFIED, indent: { firstLine: 360 } })));
  }
  if (ex.word_bank && ex.word_bank.length) {
    out.push(new Table({
      width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: [CONTENT_W],
      rows: [new TableRow({ children: [new TableCell({
        borders, width: { size: CONTENT_W, type: WidthType.DXA },
        margins: { top: 60, bottom: 60, left: 120, right: 120 },
        children: [new Paragraph({ alignment: AlignmentType.CENTER, children: runs(ex.word_bank.join("     |     "), { bold: true }) })],
      })] })],
    }));
  }
  const key = { title: `Exercise ${exIdx}`, group: KEY_GROUP, answers: [] };
  const restart = ex.numbering === "local";
  let local = 0;

  // Đọc hiểu đúng/sai: bảng Statements | True | False
  if (ex.kind === "truefalse") {
    const widths = [CONTENT_W - 2400, 1200, 1200];
    const rows = (ex.items || []).map((it) => {
      const n = restart ? ++local : ++qCounter;
      key.answers.push({ n, a: it.answer, why: it.explain });
      return [`${n}. ${it.question}`, "", ""];
    });
    out.push(new Table({
      width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: widths,
      rows: [
        new TableRow({ tableHeader: true, children: ["Statements", "True", "False"].map((h, i) => cell(h, widths[i], { header: true })) }),
        ...rows.map((r) => new TableRow({ children: r.map((c, i) => cell(c, widths[i])) })),
      ],
    }));
    answerKey.push(key);
    return out;
  }

  // Viết đoạn văn: đề, gợi ý, các dòng kẻ chấm để viết
  if (ex.kind === "writing") {
    (ex.items || []).forEach((it, ti) => {
      const n = restart ? ++local : ++qCounter;
      out.push(new Paragraph({ spacing: { before: ti ? 200 : 60, after: 40 }, keepNext: true,
        children: [new TextRun({ text: `${n}. `, bold: true }), ...runs(it.question, { bold: true })] }));
      if (it.cues?.length) {
        out.push(P("*You can use the following cues:*", { keepNext: true }));
        out.push(...bullets(it.cues));
      }
      for (let i = 0; i < (it.lines || 10); i++) {
        out.push(new Paragraph({ spacing: { before: 100, after: 0 },
          tabStops: [{ type: TabStopType.RIGHT, position: CONTENT_W, leader: LeaderType.DOT }],
          children: [new TextRun({ text: "\t" })] }));
      }
      key.answers.push({ n, a: it.answer ? `*Bài mẫu:* ${it.answer}` : "Học sinh tự viết.", why: it.explain });
    });
    answerKey.push(key);
    return out;
  }

  (ex.items || []).forEach((it) => {
    const n = restart ? ++local : ++qCounter;
    const label = ex.passage && it.blank_only ? `(${n}) ` : `${n}. `;
    // Câu sắp xếp: mỗi lượt lời / câu (a, b, c…) một dòng riêng
    if (it.parts?.length) {
      if (it.question) out.push(new Paragraph({ spacing: { after: 20 }, keepNext: true,
        children: [new TextRun({ text: label, bold: true }), ...runs(it.question)] }));
      it.parts.forEach((pt, pi) => {
        const lead = !it.question && pi === 0;
        out.push(new Paragraph({
          spacing: { after: 0 }, keepNext: true,
          indent: lead ? { left: 360, hanging: 360 } : { left: 360 },
          tabStops: lead ? [{ type: TabStopType.LEFT, position: 360 }] : undefined,
          children: [...(lead ? [new TextRun({ text: label.trim(), bold: true }), new TextRun({ text: "\t" })] : []), ...runs(pt)],
        }));
      });
      if (it.options) out.push(...optionParas(it.options));
      else if (ex.kind === "rewrite") out.push(answerLine("→ "));
      key.answers.push({ n, a: it.answer, why: it.explain });
      return;
    }
    if (it.question) {
      out.push(new Paragraph({
        spacing: { after: 20 }, keepNext: !!(it.options || ex.kind === "rewrite"),
        children: [new TextRun({ text: label, bold: true }), ...runs(it.question)],
      }));
    } else if (it.options && Math.max(...it.options.map((o) => o.replace(/\*|_/g, "").length)) <= 18) {
      out.push(...optionParas(it.options, label));
      key.answers.push({ n, a: it.answer, why: it.explain });
      return;
    } else {
      out.push(new Paragraph({ spacing: { after: 20 }, keepNext: true, children: [new TextRun({ text: label, bold: true })] }));
    }
    if (it.options) out.push(...optionParas(it.options));
    else if (ex.kind === "rewrite") out.push(answerLine(it.prompt ? `→ ${it.prompt} ` : "→ "));
    key.answers.push({ n, a: it.answer, why: it.explain });
  });
  answerKey.push(key);
  return out;
}

function answerKeySection() {
  const out = [partHeading(data.labels?.key || "PART D. ANSWER KEY (ĐÁP ÁN)", true)];
  let lastG = null;
  answerKey.forEach((k) => {
    if (k.group && k.group !== lastG) { out.push(sectionHeading(k.group)); lastG = k.group; }
    out.push(new Paragraph({ spacing: { before: 120, after: 40 }, children: [new TextRun({ text: k.title, bold: true, color: ACCENT })] }));
    const short = k.answers.every((a) => String(a.a).length <= 3 && !a.why);
    if (short) {
      out.push(P(k.answers.map((a) => `${a.n}. ${a.a}`).join("      ")));
    } else {
      k.answers.forEach((a) => out.push(P(`**${a.n}.** ${a.a}${a.why ? `  — *${a.why}*` : ""}`, { indent: { left: 360 } })));
    }
  });
  return out;
}

function toRoman(n) {
  return ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"][n] || String(n);
}

// ---------- assemble ----------
const children = [];
const title = data.title || `ĐỀ CƯƠNG ÔN TẬP TIẾNG ANH ${data.grade}`;
const UNITS = data.units || [{ unit: data.unit, unit_title: data.unit_title, vocabulary: data.vocabulary, grammar: data.grammar }];
const MULTI = !!data.units;
const unitLine = data.scope_line || (MULTI
  ? `UNIT ${UNITS.map((u) => u.unit).join(" – ")}`
  : `UNIT ${data.unit}: ${String(data.unit_title).toUpperCase()}`);
children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 },
  children: [new TextRun({ text: title.toUpperCase(), bold: true, size: 32, color: ACCENT })] }));
children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 },
  children: [new TextRun({ text: unitLine, bold: true, size: 28 })] }));
if (data.subtitle !== "") children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 160 },
  children: runs(data.subtitle || "Sách Global Success – Bộ Kết nối tri thức với cuộc sống", { italics: true }) }));
children.push(new Paragraph({ spacing: { after: 200 },
  tabStops: [{ type: TabStopType.LEFT, position: 5200 }, { type: TabStopType.RIGHT, position: CONTENT_W, leader: LeaderType.DOT }],
  children: [new TextRun("Họ và tên: ................................................"), new TextRun("\tLớp: "), new TextRun("\t")] }));

const phraseGroups = [
  ["phrases", "Cụm từ & mẫu câu cần nhớ"],
  ["phrasal_verbs", "Cụm động từ (Phrasal verbs)"],
  ["collocations", "Cụm từ kết hợp (Collocations)"],
  ["fixed_phrases", "Cụm từ cố định & mẫu câu (Fixed phrases)"],
  ["adj_prep", "Tính từ + giới từ (Adjective + preposition)"],
  ["verb_prep", "Động từ + giới từ (Verb + preposition)"],
  ["noun_prep", "Danh từ + giới từ (Noun + preposition)"],
];
function vocabSection(v) {
  const out = [];
  let sec = 0;
  if (v.words?.length) { out.push(sectionHeading(`${toRoman(++sec)}. Từ vựng theo chủ điểm (Key vocabulary)`)); out.push(vocabTable(v.words)); }
  phraseGroups.forEach(([k, label]) => {
    if (v[k]?.length) { out.push(sectionHeading(`${toRoman(++sec)}. ${label}`)); out.push(phraseTable(v[k])); }
  });
  if (v.word_families?.length) {
    out.push(sectionHeading(`${toRoman(++sec)}. Họ từ (Word families)`));
    const rows = v.word_families.map((f, i) => [String(i + 1), f.verb || "–", f.noun || "–", f.adjective || "–", f.adverb || "–"]);
    out.push(table(["STT", "Động từ (v)", "Danh từ (n)", "Tính từ (adj)", "Trạng từ (adv)"], rows, [700, 2234, 2234, 2235, 2235]));
  }
  return out;
}

UNITS.forEach((u, ui) => {
  if (MULTI) {
    if (ui > 0 && BREAKS) children.push(new Paragraph({ children: [new PageBreak()] }));
    children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: ui > 0 ? 360 : 120, after: 160 },
      shading: { type: ShadingType.CLEAR, color: "auto", fill: ACCENT },
      children: [new TextRun({ text: `UNIT ${u.unit}: ${String(u.unit_title).toUpperCase()}`, bold: true, size: 30, color: "FFFFFF" })] }));
    if (u.scope_note) children.push(P(`*${u.scope_note}*`, { alignment: AlignmentType.CENTER }));
  }
  if (u.vocabulary) {
    children.push(partHeading(MULTI ? "A. VOCABULARY (TỪ VỰNG)" : (data.labels?.vocab || "PART A. VOCABULARY (TỪ VỰNG)")));
    children.push(...vocabSection(u.vocabulary));
  }
  if (u.grammar?.length) {
    if (!MULTI && BREAKS) children.push(new Paragraph({ children: [new PageBreak()] }));
    children.push(partHeading(MULTI ? "B. GRAMMAR (NGỮ PHÁP)" : (data.labels?.grammar || "PART B. GRAMMAR (NGỮ PHÁP)")));
    u.grammar.forEach((g, i) => children.push(...grammarBlock(g, i)));
  }
  if (u.exercises?.length) {
    children.push(partHeading(MULTI ? "C. PRACTICE (LUYỆN TẬP)" : "PRACTICE"));
    qCounter = 0; KEY_GROUP = `UNIT ${u.unit}: ${String(u.unit_title).toUpperCase()}`;
    let lastG = null;
    u.exercises.forEach((ex, i) => {
      if (ex.level_label && ex.level_label !== lastG) { children.push(sectionHeading(ex.level_label)); lastG = ex.level_label; }
      children.push(...exerciseBlock(ex, i + 1));
    });
  }
});

// Practice
if (data.exercises?.length) {
  if (BREAKS) children.push(new Paragraph({ children: [new PageBreak()] }));
  children.push(partHeading(data.labels?.practice || "PART C. PRACTICE (BÀI TẬP VẬN DỤNG)"));
  let exIdx = 0, lastGroup = null;
  if (UNITS.some((u) => u.exercises?.length)) { qCounter = 0; KEY_GROUP = data.labels?.practice || "PRACTICE"; }
  data.exercises.forEach((ex) => {
    const group = ex.level_label || (ex.level ? `LEVEL ${ex.level}` : null);
    if (group && group !== lastGroup) { children.push(sectionHeading(group)); lastGroup = group; }
    children.push(...exerciseBlock(ex, ++exIdx));
  });
}
if (answerKey.length && data.answer_key !== false) children.push(...answerKeySection());

const doc = new Document({
  creator: "de-cuong-on-tap-global-success",
  title: `${title} – ${unitLine}`,
  styles: {
    default: { document: { run: { font: FONT, size: SIZE } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 26, bold: true }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0, indent: { left: 100 } } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 25, bold: true }, paragraph: { spacing: { before: 220, after: 100 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: SIZE, bold: true, italics: true }, paragraph: { spacing: { before: 120, after: 60 }, keepNext: true, outlineLevel: 2 } },
    ],
  },
  numbering: { config: [
    { reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
    { reference: "notes", levels: [{ level: 0, format: LevelFormat.BULLET, text: "!", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } }, run: { bold: true, color: ACCENT } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN, footer: data.footer_distance ?? 708 } } },
    headers: data.header === false ? undefined : { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
      children: [new TextRun({ text: data.header_text || `Tiếng Anh ${data.grade} Global Success – ${MULTI ? unitLine.replace('UNIT','Unit') : 'Unit ' + data.unit}`, italics: true, size: 18, color: "808080" })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "808080" })] })] }) },
    children,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(outPath, buf);
  console.log(`Wrote ${outPath} (${answerKey.length} exercises, ${qCounter} numbered questions)`);
});
