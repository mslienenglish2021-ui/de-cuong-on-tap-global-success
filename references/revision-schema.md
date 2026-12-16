# Định dạng "REVISION" (ver 2) – cho học sinh yếu

Dùng `scripts/build_revision.js` khi giáo viên muốn đề cương kiểu: cụm từ → từ vựng → viết lại với cụm từ → mỗi điểm ngữ pháp đi qua
**Level 1** (nhận dạng cấu trúc) → **Level 2** (kèm *Tips* cách làm) → **Level 3: Rewrite** (kèm **công thức** và **các bước B1, B2, B3**).
Mỗi dạng 2 câu. Ví dụ đầy đủ (lớp 9, Unit 1–6): `references/revision-example-lop9.py` (chạy ra JSON).

```json
{ "title": "REVISION FOR THE FIRST TERM TEST", "subtitle": "…", "answer_key": true,
  "units": [ { "title": "Unit 1: Local Community", "sections": [
    { "type": "list", "label": "*Phrasal verbs:", "items": ["get on with: hoà thuận với", "…"] },
    { "type": "list", "label": "*Vocabulary:", "items": ["artisan (n) nghệ nhân", "…"] },
    { "type": "paraphrase", "label": "*Viết lại câu với cụm từ:", "items": [
        { "pattern": "take care of ~ look after", "examples": [ { "q": "…", "prompt": "Who will take", "answer": "…" } ] } ] },
    { "type": "grammar", "title": "Wh- + to Vo", "levels": [
        { "label": "Level 1:", "questions": [ { "q": "…___…", "options": ["…","…","…","…"], "answer": "C" } ] },
        { "label": "Level 2:", "tips": ["how to get to", "…"], "questions": [ … ] },
        { "label": "Level 3: Rewrite", "formula": ["… wh- + S + can/should + Vo", "⇔ … wh- + to Vo"],
          "steps": ["B1: …", "B2: …"], "questions": [ { "q": "…", "prompt": "I can't decide", "answer": "…" } ] } ] } ] } ] }
```
Viết tips và các bước bằng tiếng Việt, câu ngắn, có ví dụ biến đổi cụ thể. Công thức, tips, các bước được in trong khung nền kem.
