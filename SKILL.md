---
name: de-cuong-on-tap-global-success
description: Soạn đề cương ôn tập theo unit Tiếng Anh 6–12 Global Success (Kết nối tri thức), xuất file Word .docx gồm từ vựng chủ điểm, cụm từ, ngữ pháp và bài tập kèm đáp án; lớp 10–12 soạn bài tập theo định dạng đề tốt nghiệp THPT từ 2025. Dùng khi người dùng xin đề cương, tài liệu ôn tập, phiếu ôn, bài tập theo unit cho lớp 6–12 Global Success, kể cả khi chỉ nói "ôn unit 5 lớp 8" hay "đề cương cuối kì anh 11".
---

# Đề cương ôn tập theo unit – Tiếng Anh 6–12 Global Success

Mục tiêu: một file .docx giáo viên in ra phát cho học sinh được ngay. Nội dung bám sát sách
học sinh, sách bài tập, đề kiểm tra và sách bài tập bổ trợ của bộ Global Success. Học sinh cần
học đúng những gì sẽ bị kiểm tra, nên độ chính xác quan trọng hơn độ dài.

## Đầu vào cần có
- **Lớp** (6/7/8/9) và **unit** (1–12). Thiếu thì hỏi một câu ngắn.
- Tuỳ chọn: có kèm phiên âm không, số câu mỗi bài, có in đáp án không, trường/giáo viên.
  Không hỏi những điều này nếu người dùng không nhắc. Mặc định: có phiên âm, có đáp án,
  8–10 câu mỗi bài.
- Nếu người dùng đính kèm tài liệu (ảnh SGK, file từ vựng, đề cũ), ưu tiên dùng tài liệu đó.

## Quy trình

### Bước 1 – Xác minh nội dung unit
Đọc `references/units.md` để lấy tên unit và ngữ pháp dự kiến. Bảng này có thể sai ở vài unit.
Vì vậy luôn kiểm tra lại bằng 2–3 lượt tìm kiếm trước khi soạn:
- `Grammar Unit <X> Tiếng Anh <lớp> Global Success` (loigiaihay.com, vietjack.com là nguồn đáng tin).
- `Tổng hợp từ vựng Unit <X> Tiếng Anh <lớp> Global Success`.
- Nếu cần bài phát âm: `Ngữ âm Unit <X> Tiếng Anh <lớp> Global Success`.

Nếu nguồn mâu thuẫn với bảng, theo nguồn đã đọc. Nếu nguồn mâu thuẫn nhau, chọn nội dung có
ở trang giải SGK (phần A Closer Look 2) và ghi chú một dòng cho người dùng.

### Bước 2 – Chọn từ vựng (PART A)
"Key vocabulary" là từ theme-based thuộc chủ điểm unit **và** thực sự được hỏi trong SGK, SBT
và đề kiểm tra. Không chép hết bảng từ vựng dài 60–80 từ của các trang tổng hợp. Lọc theo:
- Có trong Getting Started, A Closer Look 1, Skills hoặc Looking Back.
- Hay xuất hiện ở bài chọn từ, điền từ, word form.
- Bỏ từ quá cơ bản so với lớp (ví dụ "house", "big" ở lớp 8).

Mặc định 25–40 từ đơn. Mỗi từ ghi: từ, **từ loại viết tắt trong ngoặc**, phiên âm (tuỳ chọn),
nghĩa tiếng Việt đúng với ngữ cảnh của unit. Viết tắt từ loại thống nhất:
`n`, `v`, `adj`, `adv`, `prep`, `conj`, `pron`, `phr v`, `n phr`; danh từ không đếm được ghi `n [U]`.

Sau đó tách các nhóm cụm từ, mỗi nhóm 5–15 mục, chỉ những cụm có trong sách hoặc hay ra đề:
- Phrasal verbs
- Collocations (cụm kết hợp: *cause damage*, *take part in*, *do volunteer work*)
- Fixed phrases (cụm cố định, thành ngữ giao tiếp trong Everyday English)
- Tính từ + giới từ (*interested in*, *keen on*)
- Động từ + giới từ (*depend on*, *protect … from*)
- Họ từ (word families) cho những gốc hay ra word form

Phiên âm theo IPA kiểu Anh như SGK. Không chắc phiên âm của từ nào thì kiểm tra lại, đừng đoán.

### Bước 3 – Ngữ pháp (PART B)
Với mỗi điểm ngữ pháp của unit: cấu trúc (khẳng định/phủ định/nghi vấn, có thể dùng bảng),
cách dùng kèm ví dụ theo chủ điểm unit, dấu hiệu nhận biết (nếu có), lưu ý và lỗi hay gặp.
Viết phần giải thích bằng tiếng Việt, ví dụ bằng tiếng Anh. Ngắn gọn để học sinh ôn được,
không viết thành giáo trình.

### Bước 4 – Bài tập (PART C)
Đọc `references/exercise-ladder.md` và soạn theo thang ở đó: trắc nghiệm từ Level 1 đến
Level 4, rồi đến tự luận và viết lại câu (Level 5–6). Mỗi câu phải dùng từ vựng hoặc ngữ pháp
của chính unit. Ghi đáp án cho từng câu; câu từ Level 3 trở lên có giải thích ngắn.

### Bước 5 – Dựng file .docx
1. Viết toàn bộ nội dung ra một file JSON theo `references/json-schema.md`
   (ví dụ `de-cuong-lop8-unit9.json`).
2. Chạy:
   ```bash
   node <skill-dir>/scripts/build_de_cuong.js de-cuong-lop8-unit9.json "De cuong Tieng Anh 8 - Unit 9.docx"
   ```
   Script lo phần trình bày: khổ A4, Times New Roman 12, tiêu đề, bảng từ vựng, đánh số câu
   liên tục, xếp phương án A–D theo độ dài, dòng chấm cho câu viết lại, đáp án cuối file.
   Muốn chỉnh giao diện thì sửa JSON (font, font_size, accent_color) thay vì viết script mới.
3. Kiểm tra: chuyển sang PDF và xem vài trang (theo hướng dẫn "Verify the output" của skill docx
   nếu có), để chắc bảng không vỡ và tiếng Việt hiển thị đúng.

### Bước 6 – Soát lại trước khi giao
- Mỗi câu trắc nghiệm có đúng một đáp án đúng; phương án nhiễu sai rõ ràng.
- Đáp án trong PART D khớp với câu hỏi (đếm lại số câu).
- Đáp án A/B/C/D phân bố đều.
- Không có ngữ pháp vượt lớp; nghĩa tiếng Việt đúng ngữ cảnh unit.

## Định dạng REVISION (ver 2) cho học sinh yếu
Khi giáo viên đưa mẫu kiểu "REVISION FOR THE … TEST" (phrasal verbs, vocabulary, viết lại với cụm từ, ngữ pháp Level 1 → 2 → 3 có tips, công thức và các bước), dùng `scripts/build_revision.js` theo `references/revision-schema.md` thay cho `build_de_cuong.js`.

## Khi giáo viên gửi kèm đề thi sắp dùng
Mặc định không chép bất kỳ câu hỏi, đoạn văn hay câu viết lại nào của đề vào đề cương, vì đề cương phát trước cho học sinh sẽ bị coi là lộ đề. Chỉ lấy **từ vựng** của đề để bổ sung vào bảng từ của unit tương ứng, và **chế câu tương tự**: giữ điểm kiến thức (cấu trúc, dạng bài) nhưng **luôn đổi cả chủ ngữ và động từ chính**, kèm tân ngữ / ngữ cảnh. Không giữ lại cụm chủ ngữ + động từ của đề ở bất kỳ đâu (kể cả ví dụ sai/đúng trong phần lưu ý, bảng cụm từ, bài đọc), ví dụ đề có "you can chat" thì không dùng "chat" ở đâu trong đề cương. Cũng không dùng câu của đề làm ví dụ ngữ pháp.
Chỉ đưa nguyên câu của đề vào khi giáo viên yêu cầu rõ (ví dụ "có 10 câu là trong link").
Trước khi giao, dò trùng: tách chữ của đề và của nội dung JSON, liệt kê mọi cụm 5–6 từ liên tiếp trùng nhau. Mọi chỗ trùng ngoài các cụm câu lệnh chung (A, B, C or D…) phải viết lại.

## Đặt tên và giao file
Tên file: `De cuong Tieng Anh <lớp> - Unit <X>.docx` (chỉ chữ, số, khoảng trắng, `-`).
Gửi file kèm 1–2 câu: unit nào, bao nhiêu từ/bài/câu, ghi chú nếu nguồn có chỗ mâu thuẫn.

## Khi người dùng xin nhiều unit
Mỗi unit một file, trừ khi người dùng muốn gộp (ví dụ "đề cương giữa kỳ 1 lớp 7: unit 1–3").
Khi gộp, giữ thứ tự PART A–B theo từng unit, rồi phần bài tập trộn các unit, độ khó vẫn tăng dần.

## Lớp 10–12: bài tập theo định dạng đề tốt nghiệp THPT (từ 2025)
Đọc `references/thpt-format.md` trước khi soạn. Phần lý thuyết giữ như trên (từ vựng, cụm từ, họ từ, ngữ pháp từng unit),
thêm một mục "Kiến thức hay ra trong đề định dạng mới" (unit "4 – 6" chẳng hạn) gồm từ loại, lượng từ, từ nối,
mệnh đề quan hệ/rút gọn, cụm động từ tần suất cao. Phần bài tập soạn theo đúng thứ tự 7 dạng trong file đó.
Mẫu hoàn chỉnh: `references/thpt-examples/lop12-unit4-6.py` (chạy `python3 lop12-unit4-6.py out.json` rồi build bằng `build_de_cuong.js`).
