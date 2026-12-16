import json
L=lambda label,items: dict(type="list",label=label,items=items)
def PP(items): return dict(type="paraphrase",label="*Viết lại câu với cụm từ:",items=[dict(pattern=p,examples=[dict(q=q,prompt=pr,answer=a) for q,pr,a in ex]) for p,ex in items])
MC=lambda q,o,a: dict(q=q,options=o,answer=a)
RW=lambda q,p,a: dict(q=q,prompt=p,answer=a)
def G(title,l1,l2,l3,tips2,formula,steps,intro=None):
    g=dict(type="grammar",title=title,levels=[
      dict(label="Level 1:",questions=l1),
      dict(label="Level 2:",tips=tips2,questions=l2),
      dict(label="Level 3: Rewrite",formula=formula,steps=steps,questions=l3)])
    if intro: g['intro']=intro
    return g

U1=dict(title="Unit 1: Local Community",sections=[
 L("*Phrasal verbs:",["get on with: hoà thuận với, thân với","remind (ai đó) of …: gợi cho ai nhớ về","look around: xem xung quanh","come back = return: quay trở về","hand down = pass down: truyền lại","find out: phát hiện, hiểu rằng, biết rằng","take care of = look after: chăm sóc"]),
 L("*Vocabulary:",["artisan (n) nghệ nhân","community (n) cộng đồng","local community (n) cộng đồng địa phương","community helper (n) người giúp đỡ cộng đồng","garbage collector (n) người thu gom rác","firefighter (n) lính cứu hoả","police officer (n) cảnh sát","electrician (n) thợ điện","delivery person (n) người giao hàng","handicraft (n) đồ thủ công","specialities (n) đặc sản","suburb (n) ngoại ô","facilities (n) cơ sở vật chất, tiện nghi","pottery (n) đồ gốm","tourist attraction (n) điểm đến thu hút khách du lịch ~ place of interest","preserve (v) bảo tồn, giữ gìn","shorten (v) làm ngắn, rút gọn","original (a) gốc, nguyên bản","function (n) chức năng","fragrance (n) mùi hương"]),
 PP([("have a good relationship with ~ get on with",[("Nam has a good relationship with Tuan.","Nam gets","Nam gets on with Tuan."),("Mai and Hoa have a good relationship.","Mai gets","Mai gets on with Hoa.")]),
     ("take care of ~ look after",[("Who will look after your children while you’re away?","Who will take","Who will take care of your children while you’re away?")]),
     ("come back = return",[("We returned to our hometown last week.","We came","We came back to our hometown last week.")]),
     ("get information about ~ find out about",[("I’d like to get information about the site.","I’d like to find","I’d like to find out about the site.")]),
     ("give ai đó cái gì = hand down cái gì to ai đó = give cái gì to ai đó",[("My sister gave me her old clothes.","My sister handed","My sister handed down her old clothes to me."),("Old artisans teach young children the skills to make conical hats.","Old artisans pass down","Old artisans pass down the skills to make conical hats to young children.")])]),
 dict(type="grammar",title="Wh- + to Vo",levels=[
  dict(label="Level 1:",questions=[MC("I don’t know how ___ this math problem.",["solve","solving","to solve","was solving"],"C"),MC("Excuse me, can you show me how ___ the nearest bus station?",["got","getting","was getting","to get"],"D")]),
  dict(label="Level 2:",tips=["how to get to","what to do","và nhìn vào danh từ cuối câu: thời gian → **when**, nơi → **where**"],questions=[
   MC("She hasn’t decided ___ to wear to the school party.",["how","what","where","when"],"B"),MC("He wondered ___ to invite to his birthday party.",["who","what","where","when"],"A"),
   MC("Do you know ___ to do to help your best friend?",["who","what","where","when"],"B"),MC("They wanted to know ___ to take out the rubbish, at 5pm or at 6pm.",["who","what","where","when"],"D")]),
  dict(label="Level 3: Rewrite",formula=["…. wh- + chủ ngữ + can/should/must/have to + Vo","⇔ …. wh- + to Vo"],steps=["B1: bỏ chủ ngữ & bỏ can/should/must/have to","B2: thêm “to” vào trước động từ"],questions=[
   RW("I can’t decide who I should ask for advice.","I can’t decide","I can’t decide who to ask for advice."),RW("“Which course should I attend?”, said Mai.","Mai was wondering","Mai was wondering which course to attend.")])])])

U2=dict(title="Unit 2: City Life",sections=[
 L("*Phrasal verbs:",["get around: đi lại, di chuyển (trong thành phố)","carry out: tiến hành, thực hiện","come down with: bị, mắc (bệnh nhẹ: cảm, cúm)","hang out (with): đi chơi (với)","cut down on: cắt giảm","throw away: vứt đi","turn down: vặn nhỏ (âm lượng); từ chối"]),
 L("*Vocabulary:",["downtown (n) khu trung tâm thành phố","metro (n) tàu điện ngầm","sky train (n) tàu điện trên cao","public amenities (n) tiện ích công cộng","entertainment centre (n) trung tâm giải trí","concrete jungle (n) rừng bê tông","bustling (a) nhộn nhịp, hối hả","crowded (a) đông đúc","packed (a) chật ních","congested (a) tắc nghẽn","traffic jam (n) ~ traffic congestion (n) ùn tắc giao thông","rush hour (n) giờ cao điểm","construction site (n) công trường xây dựng","air pollution (n) ô nhiễm không khí","noise (n) tiếng ồn → noisy (a) ồn ào","high crime rate (n) tỉ lệ tội phạm cao","itchy eyes (n) ngứa mắt","liveable (a) đáng sống","reliable (a) đáng tin cậy","lively (a) sôi động","convenient (a) thuận tiện → convenience (n) sự thuận tiện"]),
 PP([("travel around ~ get around",[("People can travel around the city easily by metro.","People can get","People can get around the city easily by metro."),("Tourists often travel around Hoi An by bicycle.","Tourists often get","Tourists often get around Hoi An by bicycle.")]),
     ("do / conduct (a survey, an experiment) ~ carry out",[("Our class will do a survey about public transport.","Our class will carry","Our class will carry out a survey about public transport."),("The scientists conducted an experiment on air quality.","The scientists carried","The scientists carried out an experiment on air quality.")]),
     ("catch (a cold / the flu) ~ come down with",[("My father caught the flu last week.","My father came","My father came down with the flu last week.")]),
     ("spend time with ~ hang out with",[("I often spend time with my cousins at weekends.","I often hang","I often hang out with my cousins at weekends.")]),
     ("reduce ~ cut down on",[("We should reduce the use of plastic bags.","We should cut","We should cut down on (the use of) plastic bags.")])]),
 G("Double comparatives (So sánh kép)",
  [MC("The ___ you practise, the better you speak English.",["much","more","most","many"],"B"),MC("The ___ the weather is, the more people go to the beach.",["hot","hottest","hotter","more hot"],"C")],
  [MC("The more expensive the house is, the ___ people can buy it.",["few","fewest","less few","fewer"],"D"),MC("Life in our town is getting ___.",["busy and busy","busier and busier","more busier","the busier"],"B")],
  [RW("As the city grows bigger, the roads become busier.","The bigger","The bigger the city grows, the busier the roads become."),RW("When you walk faster, you get tired more quickly.","The faster","The faster you walk, the more quickly you get tired.")],
  ["Câu có **2 vế**, mỗi vế bắt đầu bằng **The + so sánh hơn**.","Tính từ ngắn → **adj-er** (hot → hotter); tính từ dài → **more + adj** (more expensive).","Bất quy tắc: good → better, bad → worse, many/much → more, little → less, few → fewer.","“Ngày càng …” → **adj-er and adj-er** / **more and more + adj**."],
  ["As / When + S1 + V + … so sánh hơn, S2 + V + … so sánh hơn","⇔ **The + so sánh hơn + S1 + V, the + so sánh hơn + S2 + V**"],
  ["B1: bỏ As / When","B2: đưa “The + so sánh hơn” lên đầu mỗi vế","B3: chép lại chủ ngữ + động từ phía sau, 2 vế ngăn bằng dấu phẩy"])])

U3=dict(title="Unit 3: Healthy Living for Teens",sections=[
 L("*Phrasal verbs:",["stay up (late): thức khuya","put off = delay: trì hoãn","give up = stop: từ bỏ","take up: bắt đầu (một thói quen / sở thích)","work out: tập thể dục","cut down on: cắt giảm","deal with: giải quyết, đối phó với"]),
 L("*Vocabulary:",["assignment (n) bài tập được giao","due date (n) = deadline (n) hạn chót","distraction (n) sự xao nhãng → distract (v)","priority (n) sự ưu tiên → give priority to: ưu tiên","accomplish (v) hoàn thành","delay (v) trì hoãn","physical health (n) sức khoẻ thể chất","mental health (n) sức khoẻ tinh thần","well-balanced (a) cân bằng","stressed out (a) căng thẳng","anxiety (n) sự lo âu → anxious (a) lo lắng","optimistic (a) lạc quan","mood (n) tâm trạng","fattening (a) gây béo","diet (n) chế độ ăn","manage time (v) quản lý thời gian","take breaks (v) nghỉ giải lao","get enough sleep (v) ngủ đủ giấc","healthy lifestyle (n) lối sống lành mạnh"]),
 PP([("delay ~ put off",[("I often delay doing my homework.","I often put","I often put off doing my homework."),("Don't delay your assignment until the last minute.","Don't put","Don't put off your assignment until the last minute.")]),
     ("stop ~ give up",[("My uncle stopped smoking last year.","My uncle gave","My uncle gave up smoking last year.")]),
     ("start (a hobby) ~ take up",[("She started yoga two months ago.","She took","She took up yoga two months ago.")]),
     ("do exercise ~ work out",[("I do exercise at the gym three times a week.","I work","I work out at the gym three times a week.")]),
     ("eat less ~ cut down on",[("You should eat less sugar.","You should cut","You should cut down on sugar.")])]),
 G("Modal verbs in first conditional sentences (Câu điều kiện loại 1 với động từ khuyết thiếu)",
  [MC("If Nam gets up early, he ___ catch the first bus.",["can","could","would","will can"],"A"),MC("If you feel stressed, you ___ talk to your parents.",["should","shouldn't","mustn't","can't"],"A")],
  [MC("If you want to lose weight, you ___ eat fattening foods.",["should","shouldn't","can","may"],"B"),MC("If it rains tomorrow, we ___ stay at home.",["may","mustn't","shouldn't","can't"],"A")],
  [RW("If you don't sleep enough, you can't focus on your lessons.","Unless","Unless you sleep enough, you can't focus on your lessons."),RW("Do exercise every day, and you may feel healthier.","If","If you do exercise every day, you may feel healthier.")],
  ["Vế **If** chia **hiện tại đơn**; vế sau: **modal + Vo**.","Chọn modal theo nghĩa: **should / shouldn't** = nên / không nên (lời khuyên); **must / mustn't** = phải / cấm; **can** = có thể, được phép; **may / might** = có lẽ."],
  ["CT1: If + S + **don't / doesn't** + Vo, S + modal + Vo ⇔ **Unless** + S + V(s/es), S + modal + Vo","CT2: **Vo …, and** + S + modal/will + Vo ⇔ **If you + Vo …,** you + modal/will + Vo","CT3: **Vo …, or** + S + will + Vo ⇔ **If you don't + Vo …,** you will + Vo"],
  ["CT1 – B1: thay “If … not” bằng “Unless”; B2: bỏ don't / doesn't, động từ về thể khẳng định (thêm s/es nếu chủ ngữ số ít).","CT2, CT3 – B1: thêm “If you” trước câu mệnh lệnh; B2: bỏ “and / or” (với “or” thì thêm “don't”)."])])

U4=dict(title="Unit 4: Remembering the Past",sections=[
 L("*Phrases & word formation (động từ → danh từ):",["keep … alive: giữ cho … tồn tại, gìn giữ","thanks to: nhờ có","be associated with: gắn liền với","worship ancestors: thờ cúng tổ tiên","observe customs: tuân theo phong tục","preserve → preservation: sự bảo tồn","protect → protection: sự bảo vệ","promote → promotion: sự quảng bá","recognise → recognition: sự công nhận","contribute → contribution: sự đóng góp","occupy → occupation: sự chiếm đóng"]),
 L("*Vocabulary:",["ancient (a) cổ xưa","historic (a) có tính lịch sử","monument (n) đài tưởng niệm, di tích","structure (n) công trình kiến trúc","magnificent (a) tráng lệ, nguy nga","heritage (n) di sản","communal house (n) đình làng","generation (n) thế hệ → future generations: các thế hệ tương lai","deep-rooted (a) ăn sâu, lâu đời","cuisine (n) ẩm thực","fish and chips (n) cá tẩm bột chiên và khoai tây chiên","takeaway (n) đồ ăn mang đi","glutinous rice (n) gạo nếp","occupied (a) bị chiếm đóng"]),
 PP([("because of ~ thanks to",[("Because of the villagers' hard work, the temple is still in good condition.","Thanks","Thanks to the villagers' hard work, the temple is still in good condition.")]),
     ("preserve ~ keep … alive",[("We should preserve our traditional festivals.","We should keep","We should keep our traditional festivals alive.")])]),
 G("Past continuous (Quá khứ tiếp diễn)",
  [MC("At 8 p.m. last night, my brother ___ his homework.",["does","did","was doing","is doing"],"C"),MC("They ___ football when it started to rain.",["were playing","was playing","play","have played"],"A")],
  [MC("While we ___ the museum, we met our teacher.",["visit","visited","were visiting","are visiting"],"C"),MC("My sister was reading a book when the phone ___.",["rings","rang","was ringing","has rung"],"B")],
  [RW("Lan was cooking dinner. Her friend arrived. (WHILE)","While","While Lan was cooking dinner, her friend arrived."),RW("The students were planting trees. It started to rain. (WHEN)","The students were planting trees","The students were planting trees when it started to rain.")],
  ["Có “**at + giờ + yesterday / last night**” → QKTD: was / were + V-ing.","**While** + hành động **dài, đang diễn ra** → QKTD.","**When** + hành động **ngắn, xen vào** → QKĐ (V2/ed)."],
  ["S1 + was/were + V-ing. S2 + V2/ed.","⇔ **While** + S1 + was/were + V-ing, S2 + V2/ed.","⇔ S1 + was/were + V-ing **when** + S2 + V2/ed."],
  ["B1: tìm hành động dài (was/were + V-ing) → đặt sau While (hoặc đứng trước when).","B2: hành động ngắn (V2/ed) giữ nguyên; While đứng đầu câu thì có dấu phẩy giữa 2 vế."]),
 G("Wish + past simple (Câu ước ở hiện tại)",
  [MC("I wish I ___ a bike.",["have","had","will have","having"],"B"),MC("She wishes she ___ taller.",["is","are","were","be"],"C")],
  [MC("My friend can't swim. He wishes he ___ swim.",["can","could","will","couldn't"],"B"),MC("We live far from school. We wish we ___ far from school.",["don't live","didn't live","lived","won't live"],"B")],
  [RW("I don't have enough time to read books.","I wish","I wish I had enough time to read books."),RW("My brother can't play the guitar.","My brother wishes","My brother wishes he could play the guitar.")],
  ["Ước trái với hiện tại → **lùi 1 thì**: am / is / are → **were**; V / V(s/es) → **V2/ed**; can → **could**; don't / doesn't + Vo → **didn't + Vo**.","Thực tế **khẳng định** → ước **phủ định**, và ngược lại."],
  ["Câu thực tế (hiện tại) ⇔ **S + wish(es) + S + V2/ed / were / could + Vo**"],
  ["B1: viết “S + wish(es)” rồi chép lại chủ ngữ (đổi I → I, my brother → he…).","B2: đổi khẳng định ↔ phủ định.","B3: lùi thì: am/is/are → were, can → could, V → V2/ed, don't/doesn't → didn't."])])

U5=dict(title="Unit 5: Our Experiences",sections=[
 L("*Phrases:",["put up (a tent): dựng (lều)","take part in = join: tham gia","go on (a trip / an eco-tour): đi (một chuyến đi)","my mind went blank: đầu óc trống rỗng","learn by rote: học vẹt","lack confidence: thiếu tự tin"]),
 L("*Vocabulary:",["experience (n, v) trải nghiệm","eco-tour (n) chuyến du lịch sinh thái","campus (n) khuôn viên trường","performance (n) buổi biểu diễn → perform (v)","snorkelling (n) lặn có ống thở","jeep (n) xe jeep","explore (v) khám phá","amazing (a) = brilliant (a) tuyệt vời","embarrassing (a) gây xấu hổ → embarrassed (a) thấy xấu hổ","exhilarating (a) phấn khích, hồ hởi","memorable (a) đáng nhớ","thrilling (a) hồi hộp, ly kỳ","unpleasant (a) khó chịu","helpless (a) bất lực","coral reef (n) rạn san hô","flora and fauna (n) hệ thực vật và động vật","team building activities (n) hoạt động gắn kết tập thể","confident (a) tự tin → confidence (n) sự tự tin"]),
 PP([("join / participate in ~ take part in",[("My class joined an eco-tour last month.","My class took","My class took part in an eco-tour last month.")]),
     ("not confident ~ lack confidence",[("Nam isn't confident when he speaks English.","Nam lacks","Nam lacks confidence when he speaks English.")])]),
 G("Present perfect (Hiện tại hoàn thành) & Past simple",
  [MC("I ___ to Phu Quoc twice.",["have been","has been","was","am"],"A"),MC("___ she ever ridden a camel?",["Have","Has","Did","Is"],"B")],
  [MC("We ___ a performance at the school festival last year.",["give","have given","gave","has given"],"C"),MC("My uncle ___ in Nha Trang since 2018.",["works","worked","has worked","is working"],"C")],
  [RW("My cousins started learning Japanese three years ago.","My cousins have","My cousins have learnt Japanese for three years."),RW("This is the first time I have ridden a jeep.","I have never","I have never ridden a jeep before.")],
  ["Dấu hiệu **HTHT** (have/has + V3): ever, never, already, yet, just, before, so far, several times, **for** + khoảng thời gian, **since** + mốc thời gian.","Dấu hiệu **QKĐ** (V2/ed): yesterday, last …, … ago, in + năm đã qua."],
  ["CT1: S + started / began + V-ing / to V … + khoảng thời gian + **ago** ⇔ S + **have / has + V3** … + **for** + khoảng thời gian","CT2: This is the first time + S + have / has + V3 ⇔ S + **have / has + never + V3** … **before**"],
  ["CT1 – B1: started / began → have / has; B2: learning → learnt (V3); B3: “… ago” → “for …” (nếu có in + năm → since + năm).","CT2 – B1: bỏ “This is the first time”; B2: thêm “never” sau have/has; B3: thêm “before” cuối câu."])])

U6=dict(title="Unit 6: Vietnamese Lifestyle: Then and Now (Getting started → Skills 1)",sections=[
 L("*Phrases:",["depend on = rely on: phụ thuộc vào","take notes = write down: ghi chép","look up: tra cứu (từ điển, thông tin)","live under the same roof: sống chung một nhà"]),
 L("*Vocabulary:",["extended family (n) gia đình nhiều thế hệ","nuclear family (n) gia đình hạt nhân (bố mẹ và con cái)","generation gap (n) khoảng cách thế hệ","family-oriented (a) coi trọng gia đình","democratic (a) dân chủ","privacy (n) sự riêng tư","memorise (v) ghi nhớ, học thuộc","pursue (v) theo đuổi","independent (a) độc lập → independence (n) sự độc lập","dependent (a) phụ thuộc","online sources (n) nguồn tài liệu trực tuyến","replace (v) thay thế","freedom (n) sự tự do","opportunity (n) cơ hội","various (a) đa dạng","electronic devices (n) thiết bị điện tử","natural materials (n) vật liệu tự nhiên"]),
 PP([("rely on ~ depend on",[("Young children rely on their parents.","Young children depend","Young children depend on their parents.")]),
     ("write down ~ take notes",[("You should write down the main ideas in class.","You should take","You should take notes of the main ideas in class.")])]),
 G("Verbs + to Vo / Verbs + V-ing",
  [MC("My parents decided ___ a new house.",["to buy","buy","buying","bought"],"A"),MC("My grandma enjoys ___ in her garden.",["work","to work","working","worked"],"C")],
  [MC("Do you mind ___ the music? I'm studying.",["turn down","to turn down","turning down","turned down"],"C"),MC("He promised ___ late for class again.",["not be","not to be","not being","to not being"],"B")],
  [RW("“Why don't we go to the folk museum?” said Tom.","Tom suggested","Tom suggested going to the folk museum."),RW("Please don't talk in the library.","Do you mind","Do you mind not talking in the library?")],
  ["**+ to Vo**: want, decide, plan, promise, agree, hope, learn, refuse.","**+ V-ing**: enjoy, mind, fancy, avoid, finish, suggest, practise, keep.","Phủ định: promise **not to** + Vo; mind **not** + V-ing."],
  ["CT1: “Let's + Vo …” / “Why don't we + Vo …?” ⇔ S + **suggested + V-ing** …","CT2: Please don't + Vo … ⇔ **Do you mind not + V-ing** …?"],
  ["CT1 – B1: bỏ Let's / Why don't we; B2: viết “S + suggested”; B3: đổi động từ sang V-ing.","CT2 – B1: bỏ “Please don't”; B2: viết “Do you mind not”; B3: động từ → V-ing, cuối câu dùng dấu “?”."])])

d=dict(title="REVISION FOR THE FIRST TERM TEST",subtitle="Tiếng Anh 9 – Global Success · Unit 1 – 6 · Năm học 2026 – 2027",units=[U1,U2,U3,U4,U5,U6])
json.dump(d,open('rev9.json','w'),ensure_ascii=False,indent=1)
d['answer_key']=False; json.dump(d,open('rev9-nokey.json','w'),ensure_ascii=False,indent=1)
