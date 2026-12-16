# Đề cương ôn tập Global Success (Tiếng Anh 6–12)

Skill cho Claude để soạn đề cương ôn tập theo unit cho sách Tiếng Anh Global Success (Kết nối tri thức), xuất file Word `.docx`.

- Lớp 6–9: từ vựng chủ điểm (từ loại, nghĩa), cụm từ, họ từ, ngữ pháp; bài tập tăng dần độ khó từ trắc nghiệm đến viết lại câu; có định dạng REVISION cho học sinh yếu.
- Lớp 10–12: bài tập theo định dạng đề tốt nghiệp THPT từ 2025 (đọc điền thông báo/tờ rơi, sắp xếp, điền cụm 18–22, Passage 1 & 2, viết lại câu, viết đoạn văn).

## Cấu trúc
- `SKILL.md` – quy trình cho Claude
- `scripts/build_de_cuong.js` – dựng .docx từ JSON (docx-js)
- `scripts/build_revision.js` – dựng bản REVISION
- `references/` – lược đồ JSON, thang bài tập, ngữ pháp theo unit, định dạng THPT, ví dụ mẫu

## Dùng
```bash
node scripts/build_de_cuong.js de-cuong.json "De cuong Tieng Anh 12 - Unit 4-6.docx"
```
Cần Node.js và gói `docx` (`npm install docx`).
