# Cấu trúc file JSON cho scripts/build_de_cuong.js

Trong mọi chuỗi có thể dùng: `**đậm**`, `__gạch chân__`, `*nghiêng*`.
Chỗ trống viết bằng 3 dấu `_` trở lên (`______`), script in nguyên, không hiểu là gạch chân.
Trong bài đọc điền từ, đánh chỗ trống là `(1) ______`, `(2) ______`…; script tự đổi thành số câu
liên tục của cả đề cho khớp với phần phương án.
Trường nào không có thì bỏ qua — script tự ẩn phần đó.

```json
{
  "grade": 8,
  "unit": 9,
  "unit_title": "Natural Disasters",
  "title": "Đề cương ôn tập Tiếng Anh 8",          // tuỳ chọn
  "subtitle": "Sách Global Success – ...",          // tuỳ chọn
  "font": "Times New Roman", "font_size": 12,       // tuỳ chọn
  "accent_color": "7B2D26", "light_color": "F5E9DC", "border_color": "B9967E", // tuỳ chọn, mã màu hex
  "answer_key": true,                                // false = không in đáp án

  "vocabulary": {
    "words": [
      { "word": "earthquake", "pos": "n", "ipa": "/ˈɜːθkweɪk/",   // ipa tuỳ chọn
        "meaning": "trận động đất", "example": "..." }            // example tuỳ chọn
    ],
    "phrasal_verbs":  [ { "phrase": "put out (a fire)", "meaning": "dập tắt", "example": "..." } ],
    "collocations":   [ { "phrase": "cause damage to sth", "meaning": "gây thiệt hại cho" } ],
    "fixed_phrases":  [ { "phrase": "be in danger", "meaning": "gặp nguy hiểm" } ],
    "adj_prep":       [ { "phrase": "safe from sth", "meaning": "an toàn khỏi" } ],
    "verb_prep":      [ { "phrase": "rescue sb from sth", "meaning": "cứu ai khỏi" } ],
    "noun_prep":      [ { "phrase": "damage to sth", "meaning": "thiệt hại đối với" } ],
    "word_families":  [ { "verb": "destroy", "noun": "destruction", "adjective": "destructive", "adverb": "destructively" } ]
  },

  "grammar": [
    {
      "title": "Past continuous (Thì quá khứ tiếp diễn)",
      "form_table": { "headers": ["Thể", "Cấu trúc"], "rows": [["(+)", "S + was/were + V-ing"]] }, // tuỳ chọn
      "form": ["I/He/She/It + was + V-ing", "..."],
      "usage": [ { "text": "Hành động đang diễn ra tại một thời điểm xác định trong quá khứ.", "example": "..." } ],
      "signals": ["at 8 p.m. yesterday", "at this time last week"],
      "notes": ["Không dùng thì tiếp diễn với động từ chỉ trạng thái: know, like, want…"]
    }
  ],

  "exercises": [
    {
      "level": 1,
      "level_label": "A. MULTIPLE CHOICE – LEVEL 1 (Nhận biết)",   // tiêu đề nhóm; bài liền nhau cùng nhãn gộp chung
      "kind": "mcq",                                               // "mcq" | "rewrite" | "fill"
      "instruction": "Choose the word whose underlined part is pronounced differently.",
      "numbering": "global",                                       // "global" (đánh số liên tục cả đề) | "local"
      "items": [
        { "question": "", "options": ["fl__oo__d", "f__oo__d", "m__oo__n", "c__oo__l"], "answer": "A", "explain": "..." }
      ]
    },
    {
      "level": 4, "level_label": "...", "kind": "mcq",
      "instruction": "Read the passage and choose the correct answer for each blank.",
      "passage": "Đoạn 1 ... (1) ______ ...\nĐoạn 2 ...",
      "items": [ { "blank_only": true, "options": ["...","...","...","..."], "answer": "B" } ]
    },
    {
      "level": 5, "level_label": "...", "kind": "fill",
      "instruction": "Fill in each blank with a word from the box.",
      "word_bank": ["flood", "rescue", "shelter"],
      "items": [ { "question": "The workers built a temporary ______ for the victims.", "answer": "shelter" } ]
    },
    {
      "level": 6, "level_label": "B. REWRITE – LEVEL 6", "kind": "rewrite",
      "instruction": "Rewrite the sentences so that they have the same meaning.",
      "items": [ { "question": "...", "prompt": "While", "answer": "While ..." } ]
    }
  ]
}
```

- `kind: "rewrite"` in một dòng chấm `→ prompt ............` dưới mỗi câu.
- `kind: "fill"` chỉ in câu hỏi (chỗ trống viết sẵn trong câu).
- Phương án trắc nghiệm ngắn tự xếp 4 cột, vừa thì 2 cột, dài thì mỗi dòng một phương án.
- Đáp án in ở PART D; câu nào có `explain` sẽ in kèm lời giải thích.

## Đề cương nhiều unit (ôn giữa kỳ / cuối kỳ)
Thay `unit`, `unit_title`, `vocabulary`, `grammar` ở cấp gốc bằng mảng `units`:
```json
{
  "grade": 6, "title": "Đề cương ôn tập cuối học kỳ I – Tiếng Anh 6",
  "scope_line": "NĂM HỌC 2026 – 2027",
  "subtitle": "Phạm vi: **Unit 4 – 5 – 6** …", "header_text": "…",
  "labels": { "practice": "PHẦN TỔNG HỢP (PRACTICE)", "key": "ĐÁP ÁN …" },
  "units": [ { "unit": 4, "unit_title": "My Neighbourhood", "scope_note": "Getting Started – A Closer Look 2",
               "vocabulary": { … }, "grammar": [ … ] } ],
  "exercises": [ … ]   // phần tổng hợp chung, đặt sau tất cả các unit
}
```
Mỗi unit bắt đầu trang mới với mục A. Vocabulary và B. Grammar.

## Thêm hai dạng bài
- `kind: "truefalse"` – có `passage`; mỗi item `{ "question": "câu nhận định", "answer": "T" | "F" }`. In bảng Statements | True | False.
- `kind: "writing"` – mỗi item `{ "question": "đề bài", "cues": [...], "lines": 8, "answer": "bài mẫu" }`. In đề, gợi ý và các dòng chấm; bài mẫu in ở phần đáp án.

## Tuỳ chọn bố cục (khi giáo viên muốn file gọn hơn)
- `"page_margin": 720` – lề (DXA; 720 = 1,27 cm, mặc định 1134 = 2 cm).
- `"content_width": 9638` – bề rộng bảng và dòng chấm (mặc định 9638).
- `"footer_distance": 528` – khoảng cách chân trang.
- `"header": false` – bỏ dòng tiêu đề đầu trang.
- `"page_breaks": false` – không ngắt trang giữa các unit / trước phần bài tập (phần đáp án vẫn sang trang mới).
- `"subtitle": ""` – bỏ dòng phụ đề dưới tiêu đề; bỏ `scope_note` của từng unit nếu không muốn in dòng phạm vi bài.
- `"answer_key": false` – bản cho học sinh, không in đáp án.

## Câu sắp xếp hội thoại / đoạn văn
Dùng `"parts": ["a. …", "b. …", "c. …"]` trong item (thay cho việc gộp bằng dấu /). Mỗi phần in một dòng riêng; `question` (tuỳ chọn) là lời dẫn đứng trước.

## Bản gọn: bài tập ngay sau từng unit
Thêm `"exercises": [...]` vào từng phần tử của `units` (cùng cấu trúc như phần bài tập chung). Script in mục **C. PRACTICE (LUYỆN TẬP)** ngay sau ngữ pháp của unit đó; số câu đánh lại từ 1 cho mỗi unit. `exercises` ở cấp gốc (nếu có) thành phần ôn tập tổng hợp cuối file. Đáp án gom ở cuối, chia nhóm theo unit.
Có thể gộp các nhóm cụm từ thành một bảng bằng khoá `"phrases"` ("Cụm từ & mẫu câu cần nhớ").
