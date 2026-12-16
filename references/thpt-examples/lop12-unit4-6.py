import json, sys
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'helpers.py')).read())

u4 = {"unit": 4, "unit_title": "Urbanisation", "scope_note": "Ôn toàn bộ Unit 4",
 "vocabulary": {
  "words": [
   W("urbanisation", "n", "sự đô thị hoá"), W("urban ≠ rural", "adj", "(thuộc) thành thị ≠ nông thôn"),
   W("urban sprawl", "n", "sự mở rộng đô thị tràn lan"),
   W("infrastructure", "n", "cơ sở hạ tầng"),
   W("high-rise (building)", "adj, n", "(nhà) cao tầng"),
   W("housing", "n [U]", "nhà ở"), W("affordable", "adj", "giá phải chăng"), W("afford", "v", "có đủ khả năng (chi trả)"),
   W("resident = city dweller", "n", "cư dân, người dân thành phố"),
   W("rush hour / peak hours", "n", "giờ cao điểm"),
   W("traffic congestion = traffic jam", "n", "ùn tắc giao thông"),
   W("crowded / overcrowded", "adj", "đông đúc / quá đông"),
   W("reliable", "adj", "đáng tin cậy"),
   W("convenience", "n", "sự tiện lợi"), W("convenient", "adj", "tiện lợi"),
   W("modernise", "v", "hiện đại hoá"),
   W("expand", "v", "mở rộng"), W("expansion", "n", "sự mở rộng"),
   W("colonial", "adj", "(thuộc) thời thuộc địa"),
   W("leisure", "n", "sự giải trí, thời gian rảnh"),
   W("unemployment", "n", "tình trạng thất nghiệp"),
   W("concern", "n", "mối lo ngại"),
   W("seek", "v", "tìm kiếm"),
   W("migrate / migration", "v / n", "di cư / sự di cư"),
   W("commute / commuter", "v / n", "đi lại (đi làm) / người đi làm xa"),
   W("liveable", "adj", "đáng sống"),
   W("green space", "n", "không gian xanh"),
   W("public transport", "n", "phương tiện công cộng"),
   W("elevated railway / metro", "n", "đường sắt trên cao / tàu điện"),
   W("gradually", "adv", "dần dần"), W("rapidly", "adv", "nhanh chóng"),
  ],
  "collocations": [
   PH("traffic congestion", "ùn tắc giao thông"), PH("affordable housing", "nhà ở giá rẻ"),
   PH("job opportunities", "cơ hội việc làm"), PH("put pressure on", "gây áp lực lên"),
   PH("in search of", "để tìm kiếm"), PH("quality of life", "chất lượng cuộc sống"),
   PH("raise awareness of", "nâng cao nhận thức về"),
  ],
  "phrasal_verbs": [
   PH("move to / move into", "chuyển đến"), PH("keep up with", "theo kịp"),
   PH("cope with = deal with", "đối phó với"), PH("make way for", "nhường chỗ cho"),
   PH("knock down = pull down", "phá dỡ"), PH("spring up", "mọc lên (nhanh)"),
   PH("cater for", "phục vụ, đáp ứng"),
  ],
  "verb_prep": [
   PH("lead to = result in", "dẫn đến"), PH("benefit from", "hưởng lợi từ"),
   PH("invest in", "đầu tư vào"), PH("be home to", "là nơi sinh sống của"),
  ],
  "adj_prep": [PH("concerned about", "lo ngại về"), PH("crowded with", "đông đúc"), PH("famous for", "nổi tiếng vì")],
  "word_families": [
   {"verb": "urbanise", "noun": "urbanisation", "adjective": "urban", "adverb": "–"},
   {"verb": "rely", "noun": "reliability", "adjective": "reliable ≠ unreliable", "adverb": "reliably"},
   {"verb": "afford", "noun": "affordability", "adjective": "affordable", "adverb": "affordably"},
   {"verb": "–", "noun": "convenience ≠ inconvenience", "adjective": "convenient", "adverb": "conveniently"},
   {"verb": "modernise", "noun": "modernisation", "adjective": "modern", "adverb": "–"},
   {"verb": "expand", "noun": "expansion", "adjective": "expansive", "adverb": "–"},
   {"verb": "employ", "noun": "employment ≠ unemployment", "adjective": "unemployed", "adverb": "–"},
   {"verb": "reside", "noun": "resident / residence", "adjective": "residential", "adverb": "–"},
   {"verb": "migrate", "noun": "migration / migrant", "adjective": "–", "adverb": "–"},
  ]},
 "grammar": [
  {"title": "Present perfect (review and extension)",
   "form_table": {"headers": ["Thể", "Chủ động", "Bị động"], "rows": [
    ["(+)", "S + have/has + V3", "S + have/has + been + V3"],
    ["(–)", "S + haven't/hasn't + V3", "S + haven't/hasn't + been + V3"],
    ["(?)", "Have/Has + S + V3?", "Have/Has + S + been + V3?"]]},
   "usage": [
    {"text": "Sự việc bắt đầu trong quá khứ, kéo dài đến hiện tại (for / since).", "example": "The city **has expanded** rapidly **since** 2010."},
    {"text": "Thay đổi / kết quả ở hiện tại (đặc biệt khi nói về đô thị hoá).", "example": "Many high-rise buildings **have been built** in this area."},
    {"text": "Sau **This is the first time** và sau **so sánh nhất … ever**.", "example": "It's the best decision she **has ever made**."},
   ],
   "signals": ["for, since, so far, up to now, recently, lately, already, yet, ever, never", "over the past/last + khoảng thời gian"],
   "notes": ["Viết lại: S + last + V2 + … ago/in … → S + haven't/hasn't + V3 + for/since …",
             "It's + time + since + S + (last) V2 → S + haven't/hasn't + V3 + for + time.",
             "This is the first time + S + have/has + V3 → S + have/has + never + V3 + before.",
             "since + mệnh đề QKĐ: The quality of life has improved since the new metro line opened."]},
  {"title": "Double comparatives (So sánh kép – diễn tả sự thay đổi)",
   "form_table": {"headers": ["Dạng", "Cấu trúc", "Ví dụ"], "rows": [
    ["Càng ngày càng (tính từ ngắn)", "adj-er and adj-er", "bigger and bigger, worse and worse"],
    ["Càng ngày càng (tính từ dài)", "more and more + adj", "more and more crowded"],
    ["Càng … càng …", "The + so sánh hơn + S + V, the + so sánh hơn + S + V", "**The bigger** the city gets, **the heavier** the traffic becomes."],
    ["Với danh từ", "The more / fewer / less + N …, the …", "**The more** cars there are, **the more** polluted the air is."]]},
   "notes": ["Không dùng 'more and more good' → 'better and better'.",
             "Hai vế đều có 'the' và đều ở dạng so sánh hơn; không dùng so sánh nhất.",
             "Viết lại: When/If/As + S + V + so sánh hơn, … → The + so sánh hơn …, the + so sánh hơn …"]},
 ]}

u5 = {"unit": 5, "unit_title": "The World of Work", "scope_note": "Ôn toàn bộ Unit 5",
 "vocabulary": {
  "words": [
   W("employ", "v", "tuyển dụng, thuê"), W("employer / employee", "n", "chủ lao động / nhân viên"),
   W("employment", "n", "việc làm"), W("unemployed", "adj", "thất nghiệp"),
   W("recruit / recruitment", "v / n", "tuyển dụng / sự tuyển dụng"),
   W("candidate = applicant", "n", "ứng viên"), W("application (letter)", "n", "(thư) xin việc"),
   W("vacancy", "n", "vị trí còn trống"),
   W("qualifications", "n", "bằng cấp, trình độ"), W("academic qualifications", "n", "bằng cấp học thuật"),
   W("salary / wage", "n", "lương (tháng/năm) / lương (giờ/tuần)"), W("bonus", "n", "tiền thưởng"),
   W("benefit", "n", "phúc lợi"),
   W("shift", "n", "ca làm việc"),
   W("challenging", "adj", "đầy thử thách"), W("rewarding", "adj", "xứng đáng, bổ ích"),
   W("stressful / tiring", "adj", "căng thẳng / mệt mỏi"),
   W("relevant (to)", "adj", "liên quan (đến)"),
   W("flexible", "adj", "linh hoạt"),
   W("supervise", "v", "giám sát"), W("responsibility", "n", "trách nhiệm"),
   W("requirement", "n", "yêu cầu"), W("require", "v", "đòi hỏi"),
   W("reliable / enthusiastic / organised", "adj", "đáng tin cậy / nhiệt tình / ngăn nắp"),
   W("satisfied", "adj", "hài lòng"),
   W("internship / intern", "n", "kỳ thực tập / thực tập sinh"),
   W("casual work", "n", "việc thời vụ"),
   W("regulation", "n", "quy định"),
   W("accountant", "n", "kế toán"),
  ],
  "collocations": [
   PH("a nine-to-five job", "công việc giờ hành chính"), PH("a well-paid job", "công việc lương cao"),
   PH("work in shifts / on the night shift", "làm theo ca / ca đêm"), PH("work overtime", "làm thêm giờ"),
   PH("on-the-job training", "đào tạo tại chỗ"), PH("flexible working hours", "giờ làm linh hoạt"),
   PH("meet production targets", "đạt chỉ tiêu sản xuất"), PH("achieve performance goals", "đạt mục tiêu công việc"),
   PH("build working relationships (with)", "xây dựng quan hệ công việc"), PH("go on a business trip", "đi công tác"),
   PH("gain work experience", "tích luỹ kinh nghiệm làm việc"), PH("an hourly wage", "lương theo giờ"),
  ],
  "phrasal_verbs": [
   PH("give up (a job)", "bỏ (việc)"), PH("take on (responsibilities / staff)", "đảm nhận / tuyển thêm"),
   PH("apply for", "nộp đơn xin"), PH("fill in (a form)", "điền (đơn)"), PH("follow in sb's footsteps", "nối nghiệp ai"),
   PH("turn down (an offer)", "từ chối (lời mời)"),
  ],
  "verb_prep": [PH("apply for / apply to", "nộp đơn xin / nộp đơn vào (công ty)"), PH("be responsible for", "chịu trách nhiệm về"), PH("deal with", "giải quyết")],
  "adj_prep": [PH("willing to + V", "sẵn lòng"), PH("satisfied with", "hài lòng với"), PH("relevant to", "liên quan đến"), PH("experienced in", "có kinh nghiệm trong")],
  "word_families": [
   {"verb": "employ", "noun": "employment / employer / employee", "adjective": "(un)employed", "adverb": "–"},
   {"verb": "apply", "noun": "application / applicant", "adjective": "applicable", "adverb": "–"},
   {"verb": "qualify", "noun": "qualification", "adjective": "qualified", "adverb": "–"},
   {"verb": "require", "noun": "requirement", "adjective": "required", "adverb": "–"},
   {"verb": "reward", "noun": "reward", "adjective": "rewarding", "adverb": "–"},
   {"verb": "supervise", "noun": "supervision / supervisor", "adjective": "supervisory", "adverb": "–"},
   {"verb": "satisfy", "noun": "satisfaction", "adjective": "satisfied / satisfying", "adverb": "–"},
   {"verb": "recruit", "noun": "recruitment / recruit", "adjective": "–", "adverb": "–"},
   {"verb": "–", "noun": "responsibility", "adjective": "responsible", "adverb": "responsibly"},
  ]},
 "grammar": [{
  "title": "Simple, compound and complex sentences (Câu đơn, câu ghép, câu phức)",
  "form_table": {"headers": ["Loại câu", "Cấu tạo", "Ví dụ"], "rows": [
   ["Câu đơn", "1 mệnh đề độc lập", "She works in shifts."],
   ["Câu ghép", "2 mệnh đề độc lập + liên từ kết hợp (for, and, nor, but, or, yet, so) hoặc ; however, / ; therefore,", "He worked overtime, **but** he didn't meet the target."],
   ["Câu phức", "1 mệnh đề chính + mệnh đề phụ (because, although, when, if, unless, while, so that, who/which…)", "**Although** she had no experience, she got the job."]]},
  "usage": [
   {"text": "Nguyên nhân – kết quả: because/as/since + mệnh đề ↔ …, so … ; because of / due to + N/V-ing.", "example": "**Because** the job was stressful, he gave it up. = The job was stressful, **so** he gave it up."},
   {"text": "Nhượng bộ: although/though/even though + mệnh đề ↔ despite / in spite of + N/V-ing ↔ but / however.", "example": "**Despite working** overtime, she couldn't finish the report."},
   {"text": "Mục đích: so that / in order that + S + can/could/will + V; to / in order to + V.", "example": "He works night shifts **so that** he can earn more money."},
   {"text": "Điều kiện: if / unless (= if … not).", "example": "**Unless** you have relevant qualifications, you won't get the job."},
  ],
  "notes": ["Không dùng 'although … but' trong cùng một câu.", "Trước 'so' và 'but' nối hai mệnh đề thường có dấu phẩy; 'however' đứng sau dấu chấm phẩy hoặc dấu chấm và có dấu phẩy theo sau.",
            "Dạng đề hay gặp: chọn liên từ phù hợp nghĩa, nối hai câu, viết lại câu với although / because / so / unless."]}]}

u6 = {"unit": 6, "unit_title": "Artificial Intelligence", "scope_note": "Chỉ ôn từ vựng và ngữ pháp Unit 6",
 "vocabulary": {
  "words": [
   W("artificial intelligence (AI)", "n", "trí tuệ nhân tạo"), W("human-like", "adj", "giống người"),
   W("interact", "v", "tương tác"), W("interactive", "adj", "mang tính tương tác"),
   W("activate", "v", "kích hoạt"), W("application", "n", "sự ứng dụng"),
   W("facial recognition", "n", "nhận diện khuôn mặt"), W("speech recognition", "n", "nhận diện giọng nói"),
   W("voice command", "n", "lệnh bằng giọng nói"),
   W("virtual", "adj", "ảo"), W("virtual reality (VR)", "n", "thực tế ảo"), W("virtual assistant", "n", "trợ lý ảo"),
   W("security", "n", "an ninh, bảo mật"), W("privacy", "n", "sự riêng tư"),
   W("advanced", "adj", "tiên tiến"), W("chatbot", "n", "chatbot, phần mềm trò chuyện"),
   W("programme", "v", "lập trình"), W("analyse", "v", "phân tích"),
   W("real-time", "adj", "theo thời gian thực"), W("effortlessly", "adv", "một cách dễ dàng"),
   W("digital", "adj", "kỹ thuật số"), W("platform", "n", "nền tảng"),
   W("hands-on", "adj", "thực hành, thực tế"), W("personalised", "adj", "được cá nhân hoá"),
   W("distance learning", "n", "học từ xa"),
   W("self-driving", "adj", "tự lái"), W("imitate", "v", "bắt chước"),
   W("upgrade", "v", "nâng cấp"), W("upload", "v", "tải lên"),
   W("milestone", "n", "cột mốc quan trọng"), W("evolution", "n", "sự tiến hoá, phát triển"),
   W("replace", "v", "thay thế"),
  ],
  "collocations": [
   PH("voice / facial recognition", "nhận diện giọng nói / khuôn mặt"), PH("in real time", "ngay lập tức"),
   PH("raise concerns about", "gây lo ngại về"), PH("job losses", "mất việc làm"),
   PH("make decisions", "đưa ra quyết định"), PH("perform tasks", "thực hiện nhiệm vụ"),
  ],
  "phrasal_verbs": [PH("take over", "tiếp quản, thay thế"), PH("carry out = perform", "thực hiện"), PH("figure out", "tìm ra, hiểu ra"), PH("rely on", "dựa vào")],
  "verb_prep": [PH("benefit from", "hưởng lợi từ"), PH("interact with", "tương tác với"), PH("replace … with", "thay … bằng")],
  "adj_prep": [PH("capable of + V-ing", "có khả năng"), PH("dependent on", "phụ thuộc vào"), PH("aware of", "nhận thức về")],
  "word_families": [
   {"verb": "interact", "noun": "interaction", "adjective": "interactive", "adverb": "interactively"},
   {"verb": "recognise", "noun": "recognition", "adjective": "recognisable", "adverb": "–"},
   {"verb": "analyse", "noun": "analysis / analyst", "adjective": "analytical", "adverb": "–"},
   {"verb": "advance", "noun": "advancement", "adjective": "advanced", "adverb": "–"},
   {"verb": "personalise", "noun": "personality", "adjective": "personalised / personal", "adverb": "personally"},
   {"verb": "automate", "noun": "automation", "adjective": "automatic / automated", "adverb": "automatically"},
   {"verb": "secure", "noun": "security", "adjective": "secure", "adverb": "securely"},
   {"verb": "evolve", "noun": "evolution", "adjective": "evolutionary", "adverb": "–"},
   {"verb": "–", "noun": "effort", "adjective": "effortless", "adverb": "effortlessly"},
  ]},
 "grammar": [{
  "title": "Active and passive causatives (Thể sai khiến chủ động và bị động)",
  "form_table": {"headers": ["Dạng", "Cấu trúc", "Ví dụ"], "rows": [
   ["Chủ động (have)", "S + have + sb + V (nguyên mẫu)", "I **had** the technician **fix** my laptop."],
   ["Chủ động (get)", "S + get + sb + to V", "I **got** my brother **to install** the app."],
   ["Bị động", "S + have/get + sth + V3 (+ by sb)", "I **had / got** my laptop **fixed** (by the technician)."]]},
  "usage": [
   {"text": "Dùng khi chủ ngữ **nhờ / thuê / yêu cầu** người khác làm việc gì cho mình.", "example": "We're going to **have** our computer system **upgraded** next month."},
   {"text": "Chia thì ở động từ **have / get**, giữ nguyên V3 (bị động) hoặc V / to V (chủ động).", "example": "She **has just had** her essay **checked** by an AI app."},
  ],
  "notes": ["have sb **do** sth (không 'to') ≠ get sb **to do** sth.",
            "Bị động: sth + **V3**, không dùng V-ing hay to V.",
            "Viết lại: S + ask/pay + sb + to V → S + have sb V / get sb to V; sb + V + sth (cho S) → S + have/get + sth + V3."]}]}

common = {"unit": "4 – 6", "unit_title": "Kiến thức hay ra trong đề định dạng mới",
 "scope_note": "Dùng cho bài đọc điền thông báo, tờ rơi, điền cụm từ / mệnh đề vào đoạn văn",
 "grammar": [
  {"title": "Cụm động từ tần suất cao (Phrasal verbs)",
   "form_table": {"headers": ["Cụm động từ", "Nghĩa", "Cụm động từ", "Nghĩa"], "rows": [
    ["set up", "thành lập", "cut down on", "cắt giảm"],
    ["take up", "bắt đầu (sở thích); chiếm (chỗ)", "break down", "hỏng"],
    ["give up", "từ bỏ", "turn down", "từ chối"],
    ["come up with", "nghĩ ra", "slow down", "chậm lại"],
    ["keep up with", "theo kịp", "pass down", "truyền lại"],
    ["put up with", "chịu đựng", "close down", "đóng cửa (vĩnh viễn)"],
    ["bring up", "nuôi nấng; nêu ra", "carry out", "tiến hành"],
    ["end up + V-ing", "rốt cuộc, cuối cùng", "find out", "tìm ra"],
    ["sign up for", "đăng ký", "run out of", "hết, cạn"],
    ["speed up", "tăng tốc", "take over", "tiếp quản"]]}},
  {"title": "Từ loại – Word form & trật tự từ",
   "usage": [
    {"text": "a/an/the/tính từ/sở hữu + **danh từ**; be/become/seem/remain + **tính từ**; **trạng từ** bổ nghĩa cho động từ/tính từ/cả câu.", "example": ""},
    {"text": "Tính từ ghép: well-paid, nine-to-five, on-the-job, high-rise, human-like, self-driving, hands-on, real-time.", "example": ""},
    {"text": "Trật tự: tính từ + danh từ bổ nghĩa + danh từ chính: valuable **work** experience, affordable **public** transport.", "example": ""}]},
  {"title": "Lượng từ và mạo từ",
   "form_table": {"headers": ["Từ", "Đi với"], "rows": [
    ["many, a few, few, a (large/growing) number of", "danh từ đếm được số nhiều (+ V số nhiều)"],
    ["much, a little, little, a great deal of, a large amount of", "danh từ không đếm được"],
    ["the number of + N số nhiều", "+ V số ít"],
    ["a / an / the / Ø", "an + âm nguyên âm (an hour, an AI app); the + vật đã xác định / duy nhất / so sánh nhất"]]}},
  {"title": "Liên từ và từ nối – Linkers",
   "form_table": {"headers": ["Ý nghĩa", "Từ nối"], "rows": [
    ["Thêm ý", "In addition, Moreover, Furthermore; in addition to / besides + N/V-ing"],
    ["Đối lập", "However, Nevertheless; although + mệnh đề; despite / in spite of + N/V-ing; unlike + N"],
    ["Nguyên nhân – kết quả", "because / as / since + mệnh đề; because of / due to / thanks to + N; Therefore, As a result, Consequently"],
    ["Mục đích", "so that / in order that + mệnh đề; to / in order to / so as to + V"]]}},
  {"title": "Mẹo làm câu điền cụm từ / mệnh đề (18–22)",
   "usage": [
    {"text": "Câu đã có động từ chính → chỗ trống là V-ing / V3 / to V / mệnh đề quan hệ / cụm giới từ.", "example": ""},
    {"text": "Câu thiếu động từ chính → chọn phương án có động từ chia thì và hoà hợp chủ ngữ đúng.", "example": ""},
    {"text": "Cụm phân từ đầu câu: chủ ngữ ngay sau dấu phẩy phải là người/vật thực hiện (V-ing) hoặc chịu tác động (V3).", "example": ""},
    {"text": "Sau dấu phẩy không dùng 'that'; 'which' có thể thay cho cả mệnh đề phía trước.", "example": ""},
    {"text": "Đọc câu trước và câu sau chỗ trống để chọn phương án hợp logic (đối lập, kết quả, ví dụ).", "example": ""}]},
 ]}

L1 = "I. ĐỌC ĐIỀN THÔNG BÁO / QUẢNG CÁO / TỜ RƠI (dạng câu 1–12)"
L2 = "II. SẮP XẾP HỘI THOẠI – LÁ THƯ – ĐOẠN VĂN (dạng câu 13–17)"
L3 = "III. ĐIỀN CỤM TỪ / MỆNH ĐỀ VÀO ĐOẠN VĂN (dạng câu 18–22)"
L4 = "IV. ĐỌC HIỂU – PASSAGE 1 (dạng câu 23–30)"
L5 = "V. ĐỌC HIỂU – PASSAGE 2 (dạng câu 31–40)"
L6 = "VI. VIẾT LẠI CÂU (SENTENCE TRANSFORMATION)"
L7 = "VII. VIẾT ĐOẠN VĂN (PARAGRAPH WRITING)"
ex = []

ex.append({"level": 1, "level_label": L1, "kind": "mcq", "instruction": FILL.format("announcement"),
 "passage": "**CITY YOUTH FORUM: HAVE YOUR SAY ON OUR CITY'S FUTURE!**\n"
  "Since 2015, dozens of high-rise buildings (1) ______ on former farmland, and our population has almost doubled. The (2) ______ the city grows, the greater the pressure on housing, transport and green spaces.\n"
  "To hear young people's ideas, the City Council is organising a Youth Forum on 15 January. Students will (3) ______ part in workshops on affordable housing and (4) ______ public transport.\n"
  "Participants should prepare a short proposal (5) ______ how to make our city more liveable. The best proposals will be presented to city planners, who have promised to consider (6) ______ them in next year's development plan.",
 "items": [
  blank(["sprang up", "have been sprung up", "are springing up", "have sprung up"], "D", "Since 2015 → hiện tại hoàn thành; spring up là nội động từ, không có bị động."),
  blank(["faster", "fast", "fastest", "more fast"], "A", "So sánh kép: The + so sánh hơn …, the + so sánh hơn …"),
  blank(["make", "do", "take", "give"], "C", "take part in: tham gia."),
  blank(["rely", "reliable", "reliably", "reliability"], "B", "Trước danh từ 'public transport' cần tính từ."),
  blank(["outlining", "outline", "outlined", "to outlining"], "A", "Rút gọn mệnh đề quan hệ chủ động (= which outlines)."),
  blank(["include", "to include", "including", "included"], "C", "consider + V-ing."),
 ]})
ex.append({"level": 1, "level_label": L1, "kind": "mcq", "instruction": FILL.format("leaflet"),
 "passage": "**GREENTECH SOLUTIONS – SUMMER INTERNSHIP PROGRAMME**\n"
  "• Are you a Grade 12 student (1) ______ in a career in engineering? Apply for our four-week summer internship!\n"
  "• Interns will receive (2) ______ training from experienced engineers and work on real projects.\n"
  "• We offer flexible working hours (3) ______ interns can balance work and study.\n"
  "• Successful applicants must be reliable, enthusiastic and willing to (4) ______ new responsibilities.\n"
  "• (5) ______ the programme is unpaid, all interns will receive a certificate and a reference letter.\n"
  "• Send your CV and a short application letter to our Human Resources Department (6) ______ 30 May.",
 "items": [
  blank(["interesting", "interested", "interest", "interestingly"], "B", "be interested in → rút gọn: a student (who is) interested in …"),
  blank(["hand-made", "hand-held", "hands-free", "hands-on"], "D", "hands-on training: đào tạo thực hành."),
  blank(["so that", "in order to", "so as to", "because of"], "A", "so that + mệnh đề (S + can + V) chỉ mục đích."),
  blank(["take off", "take on", "take after", "take in"], "B", "take on responsibilities: đảm nhận trách nhiệm."),
  blank(["Despite", "Because", "Although", "However"], "C", "Although + mệnh đề, chỉ sự nhượng bộ."),
  blank(["in", "at", "on", "by"], "D", "by + thời hạn: chậm nhất là."),
 ]})
ex.append({"level": 1, "level_label": L1, "kind": "mcq", "instruction": FILL.format("advertisement"),
 "passage": "**MEET ARIA – YOUR AI STUDY ASSISTANT**\n"
  "Tired of searching for answers for hours? ARIA is an (1) ______ AI assistant designed to help students learn more effectively.\n"
  "• (2) ______ by a simple voice command, ARIA answers your questions in real time.\n"
  "• It analyses your mistakes and creates (3) ______ exercises just for you.\n"
  "• Want your essay checked? Simply upload it and have ARIA (4) ______ it in seconds.\n"
  "• Unlike many other chatbots, ARIA is capable (5) ______ explaining difficult ideas step by step.\n"
  "• Download ARIA today and (6) ______ your study time!",
 "items": [
  blank(["advance", "advanced", "advancing", "advancement"], "B", "Tính từ advanced (tiên tiến) đứng trước cụm danh từ."),
  blank(["Activated", "Activating", "To activate", "Activate"], "A", "ARIA được kích hoạt → phân từ bị động V3."),
  blank(["personalise", "personalised", "personalising", "personality"], "B", "Tính từ personalised (được cá nhân hoá) bổ nghĩa cho exercises."),
  blank(["marked", "to mark", "mark", "marking"], "C", "have + sb/sth + V nguyên mẫu (thể sai khiến chủ động)."),
  blank(["at", "in", "of", "for"], "C", "be capable of + V-ing."),
  blank(["make use", "take advantage", "get the best", "make the most of"], "D", "make the most of + N: tận dụng tối đa."),
 ]})
ex.append({"level": 1, "level_label": L1, "kind": "mcq", "instruction": FILL.format("leaflet"),
 "passage": "**LIVING GREEN IN THE CITY – TIPS FOR CITY DWELLERS**\n"
  "• As more people move to cities, urban areas are becoming (1) ______ crowded and polluted.\n"
  "• Use public transport instead of private vehicles. It helps reduce traffic congestion during (2) ______ hours.\n"
  "• Many residents (3) ______ rooftop gardens since the city launched its 'Green Roofs' campaign last year.\n"
  "• Support local markets. (4) ______ food locally cuts transport emissions.\n"
  "• Join community clean-ups; they are a great way to (5) ______ your neighbours.\n"
  "• Remember: (6) ______ we take care of our city, the more liveable it becomes!",
 "items": [
  blank(["most and most", "more and more", "the more", "much more and"], "B", "more and more + tính từ dài: ngày càng."),
  blank(["peak", "top", "high", "full"], "A", "peak hours = rush hour: giờ cao điểm."),
  blank(["create", "created", "have created", "are creating"], "C", "since + mệnh đề QKĐ → hiện tại hoàn thành."),
  blank(["Buy", "Buying", "Bought", "To buying"], "B", "V-ing làm chủ ngữ."),
  blank(["get on", "get off", "get over", "get to know"], "D", "get to know sb: làm quen với ai."),
  blank(["the good", "better", "the better", "the best"], "C", "So sánh kép: the better …, the more liveable …"),
 ]})

ex.append({"level": 2, "level_label": L2, "kind": "mcq", "instruction": ARR, "items": [
 arr(["a. Linh: Really? What can it do?",
      "b. Huy: My school has just installed an AI robot in the library.",
      "c. Huy: It can recognise students' faces and recommend books based on their interests."],
     ["a – b – c", "b – c – a", "c – a – b", "b – a – c"], "D", "Nêu tin (b) → hỏi (a) → trả lời (c)."),
 arr(["a. Mr Long: Of course. You'll work in shifts, including some night shifts.",
      "b. Mai: Thank you for the job offer. Could you tell me about the working hours?",
      "c. Mai: That's fine. I'm used to working late."],
     ["b – a – c", "a – b – c", "b – c – a", "c – b – a"], "A", "Hỏi giờ làm (b) → trả lời (a) → phản hồi (c)."),
 arr(["a. Lucy: What's the biggest problem for you?",
      "b. Lucy: How do you find living in Ha Noi now, Nam?",
      "c. Lucy: Good idea. The more people use the metro, the less congested the roads will be.",
      "d. Nam: It's exciting, but the city has become much more crowded.",
      "e. Nam: The traffic. So I'm thinking of taking the new metro line to work."],
     ["b – a – d – e – c", "b – d – a – e – c", "d – b – a – e – c", "b – d – e – a – c"], "B", "Hỏi (b) → nhận xét (d) → hỏi vấn đề (a) → trả lời (e) → đồng tình (c)."),
 arr(["a. Mai: Really? Does it help?",
      "b. Tom: I've been using an AI app to practise my English speaking.",
      "c. Tom: A lot. It corrects my pronunciation instantly. But I worry that AI might take over teachers' jobs.",
      "d. Mai: I don't think so. Teachers do much more than correct pronunciation.",
      "e. Tom: You're right. AI should be a helper, not a replacement."],
     ["b – a – c – d – e", "b – c – a – d – e", "a – b – c – d – e", "b – a – d – c – e"], "A", "Nêu việc (b) → hỏi (a) → trả lời, lo ngại (c) → phản bác (d) → đồng tình (e)."),
 arr(["a. I am writing to apply for the position of part-time sales assistant advertised in the Youth newspaper on 2 December.",
      "b. Last summer, I worked at a bookshop, where I greeted customers and arranged window displays.",
      "c. I am currently a Grade 12 student, and I am available at weekends and on weekday evenings.",
      "d. I enclose my CV and would be happy to attend an interview at your convenience.",
      "e. This experience taught me to be reliable and to build good relationships with customers.",
      "Yours sincerely,  Pham Quynh Anh"],
     ["a – b – c – e – d", "a – c – e – b – d", "a – c – b – e – d", "c – a – b – e – d"], "C",
     "Mục đích (a) → giới thiệu (c) → kinh nghiệm (b) → bài học từ kinh nghiệm (e) → lời kết (d).", q="Dear Ms Lan,"),
 arr(["a. I've just got back from my grandparents' town, and I could hardly recognise it.",
      "b. However, the old market where I used to buy sweets has been knocked down to make way for a car park.",
      "c. Write back soon and tell me whether your hometown has changed too.",
      "d. Many high-rise buildings have been built, and a new bridge has made travelling much easier.",
      "e. The more I think about it, the more I feel that development should not destroy a town's character.",
      "Love,  Hoa"],
     ["a – b – d – e – c", "a – d – e – b – c", "d – a – b – e – c", "a – d – b – e – c"], "D",
     "Mở đầu (a) → thay đổi tích cực (d) → mặt trái 'However' (b) → suy nghĩ (e) → lời kết (c).", q="Hi Emma,"),
 arr(["a. For example, AI-powered apps can analyse a student's mistakes and suggest personalised exercises.",
      "b. Artificial intelligence is changing education in several important ways.",
      "c. Moreover, virtual reality lessons allow students to explore places they could never visit in person.",
      "d. However, schools must make sure that students do not become too dependent on these tools.",
      "e. In short, if it is used wisely, AI can make learning more effective and enjoyable."],
     ["b – c – a – d – e", "b – a – d – c – e", "b – a – c – d – e", "a – b – c – d – e"], "C", "Chủ đề (b) → ví dụ (a) → Moreover (c) → However (d) → In short (e)."),
 arr(["a. As a result, many cities face serious problems such as traffic congestion and a lack of affordable housing.",
      "b. Over the past few decades, millions of people have moved from rural areas to cities.",
      "c. Therefore, governments need to invest in infrastructure and plan urban growth carefully.",
      "d. They hope to find better jobs, education and healthcare.",
      "e. However, infrastructure has not developed as fast as the population."],
     ["b – d – e – a – c", "b – e – d – a – c", "d – b – e – a – c", "b – d – a – e – c"], "A", "Hiện tượng (b) → lý do (d) → However (e) → As a result (a) → Therefore (c)."),
]})

ex.append({"level": 3, "level_label": L3, "kind": "mcq", "instruction": FILL.format("passage"),
 "passage": "**Young people and the changing world of work**\n"
  "Young people entering the job market today have very different expectations from their parents. Many of them no longer dream of a nine-to-five job (1) ______. Instead, they look for positions that offer flexible working hours, opportunities to learn and a sense of purpose.\n"
  "This change is partly due to technology. (2) ______, many tasks can now be done from home or from a café. As a result, a growing number of young workers (3) ______.\n"
  "However, flexibility also has its downsides. (4) ______, freelancers often have no fixed income and must find new clients regularly. Experts therefore advise young people to build a wide range of skills, (5) ______.",
 "items": [
  blank(["which keeping for their whole lives", "kept them for their whole lives",
         "that they will keep for their whole lives", "they will keep it for their whole lives"], "C",
        "Mệnh đề quan hệ bổ nghĩa cho 'a nine-to-five job'."),
  blank(["Although digital tools are available", "Thanks to the Internet and digital tools",
         "Despite the Internet and digital tools", "The Internet has developed quickly"], "B",
        "Thanks to + N: nhờ có, phù hợp nghĩa nguyên nhân tích cực."),
  blank(["choosing to work as freelancers or start their own businesses", "has chosen to work as freelancers or start their own businesses",
         "to choose to work as freelancers or start their own businesses", "have chosen to work as freelancers or start their own businesses"], "D",
        "a growing number of + N số nhiều + V số nhiều; câu thiếu động từ chính."),
  blank(["Unlike employees with regular contracts", "Unlike to employees with regular contracts",
         "Different employees with regular contracts", "Although employees with regular contracts"], "A",
        "Unlike + N: không giống như."),
  blank(["that will help them adapting to a fast-changing job market", "which will help them adapt to a fast-changing job market",
         "helps them adapt to a fast-changing job market", "what will help them adapt to a fast-changing job market"], "B",
        "Sau dấu phẩy dùng which; help sb + V."),
 ]})
ex.append({"level": 3, "level_label": L3, "kind": "mcq", "instruction": FILL.format("passage"),
 "passage": "**When machines learn to see**\n"
  "Facial recognition is one of the most widely used applications of artificial intelligence. (1) ______, it can identify a person in less than a second. Today, the technology is used to unlock smartphones, check passengers at airports and even help find missing children.\n"
  "(2) ______. Some cities have had thousands of cameras installed in public places, and critics worry that people are being watched without their permission. In addition, studies have shown that some systems make more mistakes with certain groups of people, (3) ______.\n"
  "To deal with these problems, several countries have introduced laws (4) ______. Experts believe that the more open companies are about how the technology works, (5) ______.",
 "items": [
  blank(["Compared a face with millions of images stored in a database", "To be compared a face with millions of images stored in a database",
         "Comparing a face with millions of images stored in a database", "It compares a face with millions of images stored in a database"], "C",
        "Cụm phân từ chủ động, chủ ngữ 'it' (công nghệ) thực hiện việc so sánh."),
  blank(["Raising serious concerns about privacy", "Which has raised serious concerns about privacy",
         "Despite serious concerns about privacy", "However, the technology has also raised serious concerns about privacy"], "D",
        "Cần một câu hoàn chỉnh mang ý đối lập với đoạn 1."),
  blank(["that could lead to unfair treatment", "which could lead to unfair treatment",
         "could lead to unfair treatment", "leading them unfair treatment"], "B",
        "which thay cho cả mệnh đề trước; sau dấu phẩy không dùng that."),
  blank(["that limit how and where facial recognition can be used", "limiting how and where facial recognition can use",
         "to be limited how facial recognition is used", "which limits how and where facial recognition can be used"], "A",
        "laws (số nhiều) → limit; công nghệ được sử dụng → can be used."),
  blank(["people will trust it more", "more people trust it", "the more people will trust it", "the most people will trust it"], "C",
        "So sánh kép: the more …, the more …"),
 ]})

ex.append({"level": 4, "level_label": L4, "kind": "mcq", "instruction": READ,
 "passage": "**The rise of the '15-minute city'**\n"
  "Imagine a city where you can reach your school, workplace, supermarket and park within a 15-minute walk or bike ride from home. This is the idea behind the '15-minute city', a planning concept that has attracted attention from urban planners around the world. Paris, for example, has made it a key part of its development strategy.\n"
  "Supporters argue that the concept offers many benefits. When daily needs are close by, people drive less, which reduces traffic congestion and air pollution. Residents also spend less time commuting and more time with their families. Moreover, local shops and cafés **thrive** because people tend to shop in their own neighbourhoods.\n"
  "However, the idea has its critics. Some worry that it may raise property prices in well-planned areas, pushing low-income families further from the city centre. __Others point out that it is difficult to apply the model to large cities that have already been built around cars.__ In many cities, homes, offices and shopping areas are far apart, and redesigning them would be extremely costly.\n"
  "Despite these challenges, many experts believe that elements of the 15-minute city can be introduced gradually. Adding bike lanes, opening small parks and allowing shops on the ground floors of apartment buildings are simple steps towards this goal. In this way, cities can become more liveable without rebuilding **them** from scratch.",
 "items": [
  mcq("Which of the following is NOT mentioned as a benefit of the 15-minute city?",
      ["less traffic congestion", "cleaner air", "more time with family", "cheaper housing"], "D", "Đoạn 3 còn nói giá nhà có thể tăng."),
  mcq("The word **thrive** in paragraph 2 is closest in meaning to ______.", ["struggle", "close down", "do well", "move away"], "C", "thrive = phát triển mạnh, làm ăn tốt."),
  mcq("Which of the following best paraphrases the underlined sentence in paragraph 3?",
      ["Some people say the model is hard to use in big cities that were designed around cars.",
       "Large cities have been rebuilt so that cars are no longer needed.",
       "Critics believe that cars should be banned in large cities.",
       "It is easy to apply the model to cities designed for cars."], "A", "difficult to apply … cities built around cars."),
  mcq("The word **them** in paragraph 4 refers to ______.", ["bike lanes", "small parks", "cities", "apartment buildings"], "C", "rebuilding them (cities) from scratch."),
  mcq("Which of the following is TRUE according to the passage?",
      ["The concept has been rejected by all urban planners.", "Paris has included the idea in its development strategy.",
       "Property prices always fall in 15-minute cities.", "The idea can only be introduced all at once."], "B", "Đoạn 1: Paris."),
  mcq("According to paragraph 3, low-income families might be affected because ______.",
      ["they cannot use bike lanes", "higher property prices may push them away from the centre",
       "local shops would close", "they prefer driving to work"], "B", "pushing low-income families further from the city centre."),
  mcq("In which paragraph does the writer mention possible disadvantages of the idea?",
      ["Paragraph 1", "Paragraph 2", "Paragraph 3", "Paragraph 4"], "C", "Đoạn 3: However, the idea has its critics."),
  mcq("Which of the following best summarises the passage?",
      ["Paris is the only city that has become a 15-minute city.", "Cars should be removed from all city centres.",
       "Living in a 15-minute city is too expensive for most people.",
       "The 15-minute city offers clear benefits but faces challenges, so it may be best introduced step by step."], "D",
      "Bài nêu khái niệm, lợi ích, hạn chế và cách áp dụng dần."),
 ]})

ex.append({"level": 5, "level_label": L5, "kind": "mcq", "instruction": READ,
 "passage": "**Is a four-day week the future of work?**\n"
  "For more than a century, the five-day, 40-hour week has been the standard in most countries. Recently, however, a growing number of companies have experimented with a four-day week, in which employees work fewer hours without a cut in pay.\n"
  "One of the largest trials took place in the United Kingdom in 2022, when around 60 companies and nearly 3,000 employees took part for six months. [I] The results were striking. [II] Most companies reported that productivity stayed the same or even improved, while staff said they felt less stressed and more satisfied with their jobs. [III] At the end of the trial, the majority of the companies decided to continue with the new schedule. [IV]\n"
  "Supporters argue that a shorter week benefits both workers and employers. Employees have more time for their families, hobbies and rest, which helps prevent burnout. Employers, in turn, find it easier to attract and **retain** talented staff. __Because workers are well rested, they tend to make fewer mistakes and take fewer days off sick.__\n"
  "Nevertheless, the four-day week is not suitable for every job. Hospitals, schools and shops need staff every day, so introducing it there would require careful planning and possibly more employees. Some workers also find that they have to squeeze five days' work into four, which can make their working days longer and more stressful. Therefore, experts suggest that companies should test the idea carefully before **adopting** it permanently.",
 "items": [
  mcq("Where in paragraph 2 does the following sentence best fit?\n*Many employees also reported sleeping better and spending more time with their families.*",
      ["[I]", "[II]", "[III]", "[IV]"], "C", "'also reported' nối tiếp câu về kết quả mà nhân viên báo cáo."),
  mcq("According to paragraph 1, in a four-day week, employees ______.",
      ["work fewer hours but keep the same pay", "work longer hours for less pay", "work only from home", "lose some of their holidays"], "A", "work fewer hours without a cut in pay."),
  mcq("The word **retain** in paragraph 3 is closest in meaning to ______.", ["dismiss", "keep", "train", "pay"], "B", "retain staff = giữ chân nhân viên."),
  mcq("Which of the following best paraphrases the underlined sentence in paragraph 3?",
      ["Workers who make mistakes need more rest.", "Workers who take days off sick are usually well rested.",
       "Making mistakes causes workers to feel tired.", "Well-rested workers usually make fewer errors and are absent through illness less often."], "D",
      "fewer mistakes = fewer errors; fewer days off sick = absent through illness less often."),
  mcq("Which of the following is NOT mentioned as a benefit of the four-day week?",
      ["less stress", "more time for family", "higher salaries", "easier recruitment of staff"], "C", "Bài nói lương giữ nguyên, không tăng."),
  mcq("The word **adopting** in paragraph 4 is OPPOSITE in meaning to ______.", ["accepting", "introducing", "rejecting", "using"], "C", "adopt (áp dụng) ≠ reject (bác bỏ)."),
  mcq("Which of the following best summarises paragraph 4?",
      ["Hospitals and schools have all switched to a four-day week.", "The four-day week may not suit every job and should be tested carefully.",
       "Workers prefer longer working days.", "Experts believe the four-day week should be banned."], "B", "Đoạn 4: hạn chế và lời khuyên thử nghiệm cẩn thận."),
  mcq("Which of the following is TRUE according to the passage?",
      ["Productivity fell sharply during the UK trial.", "All companies stopped the trial early.",
       "Every job can easily switch to a four-day week.", "The UK trial lasted for six months."], "D", "Đoạn 2: for six months."),
  mcq("Which of the following can be inferred from the passage?",
      ["The four-day week will soon replace the five-day week everywhere.", "The success of a four-day week partly depends on the type of work.",
       "Employers in the UK trial were unhappy with the results.", "Shorter working weeks always make employees more stressed."], "B",
      "Đoạn 4: không phù hợp với mọi công việc."),
  mcq("Which of the following best summarises the passage?",
      ["The four-day week has brought promising results, but it needs careful planning because it does not suit every workplace.",
       "The four-day week has failed in most companies.", "Workers in the UK now work only four days a week.",
       "A shorter working week is only good for employers."], "A", "Bài nêu thử nghiệm, lợi ích và hạn chế."),
 ]})

ex.append({"level": 6, "level_label": L6, "kind": "rewrite", "instruction": "Rewrite each of the following sentences without changing its meaning. (Present perfect & double comparatives)", "items": [
 RW("She last visited her hometown in 2020. (SINCE)", "She hasn't", "She hasn't visited her hometown since 2020."),
 RW("It is the first time I have taken the new metro line.", "I have never", "I have never taken the new metro line before."),
 RW("They started building the new bridge two years ago.", "They have been", "They have been building the new bridge for two years."),
 RW("As the city gets bigger, the traffic becomes heavier.", "The bigger", "The bigger the city gets, the heavier the traffic becomes."),
 RW("If housing is more expensive, it is harder for young people to buy a home.", "The more expensive", "The more expensive housing is, the harder it is for young people to buy a home."),
 RW("The air in our city is getting more polluted all the time. (MORE AND MORE)", "The air in our city", "The air in our city is getting more and more polluted."),
]})
ex.append({"level": 6, "level_label": L6, "kind": "rewrite", "instruction": "Rewrite each of the following sentences using the word in brackets. (Compound and complex sentences)", "items": [
 RW("Mai had little work experience, but the company offered her the job. (ALTHOUGH)", "Although", "Although Mai had little work experience, the company offered her the job."),
 RW("Because the job was too stressful, Tom gave it up. (SO)", "The job", "The job was too stressful, so Tom gave it up."),
 RW("Despite working overtime, she couldn't meet the production target. (ALTHOUGH)", "Although", "Although she worked overtime, she couldn't meet the production target."),
 RW("You must have relevant qualifications. Otherwise, you won't be offered the job. (UNLESS)", "Unless", "Unless you have relevant qualifications, you won't be offered the job."),
 RW("He works night shifts. He wants to earn more money. (SO THAT)", "He works night shifts", "He works night shifts so that he can earn more money."),
]})
ex.append({"level": 6, "level_label": L6, "kind": "rewrite", "instruction": "Rewrite each of the following sentences using the active or passive causative.", "items": [
 RW("A technician repaired our robot vacuum cleaner yesterday. (HAD)", "We", "We had our robot vacuum cleaner repaired (by a technician) yesterday."),
 RW("The teacher asked an AI app to check the students' essays. (HAD)", "The teacher", "The teacher had an AI app check the students' essays."),
 RW("I will ask my brother to install the new software. (GET)", "I will", "I will get my brother to install the new software."),
 RW("Someone is going to upgrade our school's computer system next month. (HAVE)", "We are going", "We are going to have our school's computer system upgraded next month."),
 RW("The company paid experts to analyse its customer data. (GOT)", "The company", "The company got experts to analyse its customer data. / The company got its customer data analysed by experts."),
 RW("A professional photographer took her portfolio photos. (HAD)", "She", "She had her portfolio photos taken by a professional photographer."),
]})

ex.append({"level": 7, "level_label": L7, "kind": "writing", "instruction": "Write a paragraph (120–150 words) on ONE of the following topics.", "items": [
 {"question": "Write a paragraph about the advantages and disadvantages of urbanisation.",
  "cues": ["Advantages: more job opportunities, better education and healthcare, modern infrastructure", "Disadvantages: traffic congestion, pollution, expensive housing, urban sprawl",
           "Useful language: … has led to … / The more …, the more … / However, … / In conclusion, …"],
  "lines": 12,
  "answer": "Urbanisation has brought both benefits and problems. On the one hand, it has created more job opportunities for people from rural areas. Cities also offer better schools, hospitals and modern infrastructure, so people living there can enjoy a higher quality of life. In addition, the growth of cities has helped the economy develop quickly. On the other hand, urbanisation has led to serious problems. As more people move to cities, roads have become more and more crowded, and traffic congestion during rush hour is a daily nightmare. Air pollution has also increased because of the growing number of vehicles and factories. Moreover, housing has become so expensive that many young people cannot afford a home. In conclusion, urbanisation is unavoidable, but the government should plan it carefully so that cities remain liveable for everyone."},
 {"question": "Write a paragraph about the qualities a person needs to succeed in the world of work.",
  "cues": ["relevant qualifications and skills; willingness to learn", "reliability, responsibility, good communication and teamwork", "ability to cope with pressure and adapt to change",
           "Useful language: First, … / Although …, … / so that … / Therefore, …"],
  "lines": 12,
  "answer": "To succeed in today's world of work, a person needs several important qualities. First, relevant qualifications and skills are essential, but employers also value people who are willing to keep learning. Technology changes so quickly that workers must update their knowledge regularly so that they do not fall behind. Second, a good employee should be reliable and responsible. If you always meet deadlines and do your work carefully, your manager will trust you with more important tasks. Third, communication and teamwork skills are necessary because most jobs require us to build good working relationships with colleagues and clients. Finally, successful workers are able to cope with pressure and adapt to change. Although some tasks may be stressful, they stay calm and look for solutions. Therefore, besides knowledge, young people should develop these personal qualities to prepare for their future careers."},
 {"question": "Write a paragraph about the benefits and risks of artificial intelligence in our daily lives.",
  "cues": ["Benefits: virtual assistants, personalised learning, medical diagnosis, self-driving cars", "Risks: job losses, privacy and security problems, over-dependence on technology",
           "Useful language: AI is capable of … / We can have … done by AI / However, … / In short, …"],
  "lines": 12,
  "answer": "Artificial intelligence has become part of our daily lives, bringing both benefits and risks. On the positive side, AI makes many tasks faster and easier. Virtual assistants can answer our questions in real time, and students can have their essays checked by AI apps in seconds. In medicine, AI is capable of analysing scans to help doctors detect diseases earlier. In the future, self-driving cars may also reduce traffic accidents caused by human error. However, AI also raises serious concerns. Many people fear that machines will take over their jobs, especially simple and repetitive ones. In addition, AI systems collect huge amounts of personal data, which may threaten our privacy and security. Finally, if we rely on AI too much, we may stop thinking for ourselves. In short, AI is a powerful tool, but we should use it wisely and responsibly."},
]})

data = {"grade": 12, "title": "ĐỀ CƯƠNG ÔN TẬP CUỐI HỌC KỲ I – TIẾNG ANH 12", "scope_line": "NĂM HỌC 2026 – 2027",
 "subtitle": "Phạm vi: **Unit 4, Unit 5** (toàn bài) và **Unit 6** (từ vựng + ngữ pháp) – Sách Global Success. Bài tập theo định dạng đề thi tốt nghiệp THPT từ năm 2025.",
 "header_text": "Đề cương ôn tập cuối học kỳ I – Tiếng Anh 12 Global Success – Unit 4–6",
 "labels": {"practice": "PART C. LUYỆN TẬP THEO ĐỊNH DẠNG ĐỀ THI", "key": "ĐÁP ÁN VÀ HƯỚNG DẪN"},
 "answer_key": True, "units": [u4, u5, u6, common], "exercises": ex}
json.dump(data, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(sum(len(e["items"]) for e in ex), Counter(i["answer"] for e in ex if e["kind"] == "mcq" for i in e["items"]))
