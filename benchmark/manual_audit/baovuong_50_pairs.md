# Phiếu Chấm mẫu 50 Cặp — Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974)

- **Nguồn thành phẩm:** `DELIVERABLES_BAOVUONG/04_dong_hang/BAOVUONGTAMMUOI_parallel.tsv` (`1,032` cặp)
- **Phương pháp rút mẫu:** Ngẫu nhiên phân tầng (`seed=42`, `n=50` cặp).
- **Quy ước gắn nhãn vào cột `label` trong file `.tsv` (hoặc ngay dưới từng cặp):**
  - `OK`: Đúng nghĩa, đúng ranh giới (theo 7 tiêu chí Mục 6 `Guideline.pdf`).
  - `OMISSION`: Vế Việt bỏ sót ý quan trọng có ở vế Hán.
  - `ADDITION`: Vế Việt chứa thêm nội dung của câu khác hoặc chú thích thừa.
  - `MISSING`: Thiếu 1 vế (rỗng Hán hoặc rỗng Việt).

> **Mẹo chấm nhanh:** Bạn chỉ cần mở `baovuong_50_pairs.tsv` (bằng Excel hoặc VS Code) để gõ nhãn `OK` / `OMISSION` / `ADDITION` vào cột `label`, sau đó chạy `python benchmark/manual_audit_sampler.py --summarize` để tự động tính bảng tỷ lệ lỗi!

---

### Mẫu 01 — Dòng TSV `5` | `bv_s01` | Trang `Vi:6-7|Zh:6` | Kiểu `1-1`
- **Hán:** 顧二百餘年，幾成廢典，流通機塞，蓮大師尚欲見而未能。
- **Việt:** Trên hai trăm năm trở lại kinh điển ít oi gần như phế bỏ, phần giao thông lại trở ngại.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 02 — Dòng TSV `37` | `bv_s03` | Trang `Vi:9-12|Zh:7-9` | Kiểu `1-2`
- **Hán:** 況復彌陀世尊功德光明威神相好各八萬四千，如紫金山，處大蓮華師子之座，莊嚴赫奕超過虛空，大海彌盧所不能及。
- **Việt:** Công đức quang minh oai thần, tám vạn bốn ngàn tướng hảo của đức A-Di-Đà Thế-Tôn to lớn không thể nói hết được. Đức Phật ngự tọa trên tòa sư tử liên hoa lớn như núi vàng, trang nghiêm rạng rỡ hơn cả hư không, rộng hơn biển cả.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 03 — Dòng TSV `57` | `bv_s04` | Trang `Vi:13-18|Zh:9-12` | Kiểu `1-1`
- **Hán:** 且謂如是極樂世界為是在境？
- **Việt:** Thế giới Cực-Lạc là cảnh thật hay do tâm tưởng?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 04 — Dòng TSV `64` | `bv_s04` | Trang `Vi:13-18|Zh:9-12` | Kiểu `1-1`
- **Hán:** 此是聖人誠言，焉敢不信？
- **Việt:** Đây là lời chơn thật của bậc Thánh nhơn há dám không tin!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 05 — Dòng TSV `84` | `bv_s04` | Trang `Vi:13-18|Zh:9-12` | Kiểu `3-1`
- **Hán:** 真心即心即境。妄心生滅無據；真心不動不搖。
- **Việt:** Chơn tâm thì tức tâm tức cảnh, vọng tâm thì sanh diệt không chỗ y, chơn tâm thì không động không đổi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 06 — Dòng TSV `107` | `bv_s04` | Trang `Vi:13-18|Zh:9-12` | Kiểu `1-1`
- **Hán:** 以是義觀，既十方空剎依正色心是我本有，我今決志求生本有之土、求見本有之佛，有何不可而謂外求？
- **Việt:** Đã rõ mười phương hư không quốc độ y chánh sắc tâm có đủ nơi ta, ta phải quyết chí cầu sanh cõi thật có đó, cầu thấy Phật thật có đó, thật có sao không cầu mà bảo là ngoại cầu?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 07 — Dòng TSV `128` | `bv_s05` | Trang `Vi:19-22|Zh:12-13` | Kiểu `1-1`
- **Hán:** 大師之辯豈不稱可佛心、深符經旨？
- **Việt:** Sự biện luận của Đại sư há lại không phù hợp với ý kinh, xứng với tâm Phật?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 08 — Dòng TSV `165` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `2-2`
- **Hán:** 始自鷲嶺敷宜，次羨廬山繼軌，十方稱讚、諸祖傳持，自昔至今有自來矣。但其說或不能一，致後學不得其歸。
- **Việt:** Trước tiên pháp môn được thuyết giảng tại núi Linh-Thứu, sau đó tại Lô-Sơn kế thừa nghi quỷ. Pháp môn này có từ xưa nay, mười phương xưng tán, chư Tổ truyền trì, nhưng trong sự thuyết giảng không đồng nên kẻ hậu học khó nắm được chỗ chỉ quy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 09 — Dòng TSV `171` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `1-1`
- **Hán:** 日觀既爾，餘觀例爾。
- **Việt:** Nhựt quán như vậy, các quán khác cũng thế.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 10 — Dòng TSV `199` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `3-1`
- **Hán:** 又彼世尊相好光明微妙廣大，眾生狹劣想念難成。佛令於真身觀前先令想像，佛必坐座。又先觀座，座觀若成，則當想像。
- **Việt:** Lại nữa, Thế Tôn cõi Cực-Lạc có tướng hảo quang minh vi diệu rộng lớn mà tâm tưởng chúng sanh lại kém cỏi nên tưởng niệm khó thành, do đó đức Phật bảo khi quán tưởng chơn thân nên trước nhìn hình tượng đức Phật ngồi trên bảo tọa, đầu tiên là quán tòa sen, khi quán tòa sen được rồi mới quán đến hình tượng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 11 — Dòng TSV `226` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `2-1`
- **Hán:** 疏云：良以圓解全異小乘。小昧惟心，佛從外有，是故心佛其體不同。
- **Việt:** Trong kinh sớ nói: Nếu giải theo viên giáo thì hoàn toàn khác với tiểu thừa, vì tiểu thừa không rõ được lý duy tâm, cho rằng có một đức Phật nên thể của tâm, Phật không đồng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 12 — Dòng TSV `230` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `4-1`
- **Hán:** 以一切法一一皆具一切法故，是故今家立於惟色惟香等義。又云：毘盧遮那遍一切處，一切諸法皆是佛法。所謂眾生性德之佛，非自非他、非因非果，即是圓常大覺之體。故知果佛圓明之體，是我凡夫本具性德，故四三昧通名念佛。
- **Việt:** Vì tất cả pháp mỗi mỗi đều đủ các pháp nên nay mới lập các nghĩa duy sắc, duy hương v.v... Lại đức Tỳ-Lô-Giá-Na biến khắp nơi, tất cả pháp đều là phật pháp, nghĩa là chúng sanh có đủ tánh đức Phật, không tự, không tha, không nhơn, không quả, tức là thể viên thường đại giác, thể Phật quả viên minh, phàm phu vốn đủ tánh đức Phật, cho nên tứ tam muội thông gọi là niệm Phật.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 13 — Dòng TSV `260` | `bv_s07` | Trang `Vi:31-35|Zh:17-18` | Kiểu `1-1`
- **Hán:** 雖然見有不同，皆即彌陀一體。
- **Việt:** Tất cả là nhứt thể Di-Đà nhưng mắt ta thấy không đồng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 14 — Dòng TSV `281` | `bv_s08` | Trang `Vi:36-40|Zh:18-20` | Kiểu `1-1`
- **Hán:** 此等見解其類甚多，必是天魔波旬昔恨未消所遣來者，令同我形服壞我道法而無遺餘。
- **Việt:** Chỗ kiến giải của những hạng này rất nhiều, ấy do thiên ma ba-tuần oán giận từ lâu khiến nay hình dáng y phục như ta phá đạo ta, không thể khai ngộ được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 15 — Dòng TSV `308` | `bv_s08` | Trang `Vi:36-40|Zh:18-20` | Kiểu `5-1`
- **Hán:** 不知慧解如人之目、道行如人之足，有目無足，雖見而不能行；有足無目，雖行而不能見。以不見故必墮坑塹，以不行故奚到寶所？雖不能到，還識是非；既墮坑塹，身命俱失。
- **Việt:** Không biết huệ giải như mắt, đạo hạnh như chân, có mắt không chân tuy thấy nhưng không đi được, có chân không mắt tuy đi nhưng không thấy được gì, vì không thấy nên ắt phải rơi vào hố sâu, vì không đi được dù thấy được bảo sở, nhưng không thể đến tuy không đến nhưng vẫn biết thị phi mặc dầu vậy vẫn bị rơi vào hố sâu thân mạng đều mất.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 16 — Dòng TSV `324` | `bv_s09a` | Trang `Vi:41-43|Zh:20-21` | Kiểu `6-1`
- **Hán:** 我平生一切都罷了。參禪非我所望，不知且念些阿彌陀佛以度生世。苟不折本，足矣。」於是反怠其身，曾未深省。倘或忽遇些些兒得志趣，便自無量惡作依舊一時現前，莫之能禦也。念佛如此，何益之有？
- **Việt:** Bình sanh tôi tất cả chưa xong, tham thiền không phải là điều tôi mong mỏi, vã lại niệm A-Di-Đà Phật là để độ sanh nên chẳng được gì, như vậy tự sanh lười biếng chưa từng suy nghiệm, thoảng hoặc hốt nhiên được chút ít đắc chí liền có vô lượng điều xấu ác hiện đến làm sao chế ngự được, niệm Phật như vậy đâu có được gì.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 17 — Dòng TSV `347` | `bv_s09a` | Trang `Vi:41-43|Zh:20-21` | Kiểu `1-1`
- **Hán:** 六年苦行，降魔說法，於無生滅平等法中唱生唱滅、賣弄千端，攪動世界、惱亂一切，使平地上死人無數，豈不天下太平。
- **Việt:** Một đời mô phạm, sáu năm khổ hạnh, hàng ma thuyết pháp, nơi pháp bình đẳng vô sanh vô diệt, nói sanh nói diệt, quấy động thế giới, não loạn tất cả, phá lộng hiển chơn, khiến người người tỏ ngộ, há không phải thiên hạ thái bình sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 18 — Dòng TSV `359` | `bv_s10` | Trang `Vi:45-48|Zh:22-23` | Kiểu `1-1`
- **Hán:** 夫二土者，即諸佛折攝二門也。
- **Việt:** Nói hai cõi là chư Phật phân rõ sự khổ sự vui của hai thế giới.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 19 — Dòng TSV `389` | `bv_s10` | Trang `Vi:45-48|Zh:22-23` | Kiểu `1-1`
- **Hán:** 且放下者，但放下世間業緣耳，豈是放下精進體道之心哉？
- **Việt:** Vả lại nói buông bỏ chỉ là buông bỏ nghiệp duyên thế gian chứ không phải buông bỏ tâm tinh tấn tu đạo được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 20 — Dòng TSV `393` | `bv_s10` | Trang `Vi:45-48|Zh:22-23` | Kiểu `2-1`
- **Hán:** 又修故離斷、無修離常，斷常既離，則異乎所問而直生安樂世界，以二大士為同修，日與彌陀佛相對，彼時知何法而不可問、何行而不可學、何疑而不可除、何求而不可得。既無退轉，則此忻厭豈不是成無上正覺之大因行哉！
- **Việt:** Lại tu là dứt đoạn thường, đoạn thường đã hết thì còn đâu để hỏi, liền sanh về thế giới Cực-Lạc diện kiến đức A-Di-Đà và hai vị đại sĩ, vậy còn pháp nào mà không thể hỏi, hạnh nào mà không thể học, nghi nào mà không thể trừ, điều mong cầu nào mà không thể được, được bất thối chuyển, thì pháp hân yếm này há không phải là nhơn hạnh để thành vô thượng chánh giác sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 21 — Dòng TSV `416` | `bv_s11` | Trang `Vi:49-51|Zh:23-24` | Kiểu `2-1`
- **Hán:** 古云：即今休去便休去，欲覓了時無了時。斯之謂也。
- **Việt:** Cổ nhơn nói: Ngày nay yên nghỉ thì nên yên nghỉ, còn đợi cho xong thì không bao giờ xong, hãy nên suy nghĩ đó!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 22 — Dòng TSV `451` | `bv_s12` | Trang `Vi:52-58|Zh:25-27` | Kiểu `2-1`
- **Hán:** 如其先有微善得生人中，尚世世貧窮孤苦、多病短命、癲癎失志、盲聾瘖瘂、疥癲癰疽、膿血諸衰，百千等苦以自莊嚴，眾怨境界畢集其身，親族棄捨不可堪忍。此皆殺業既深，故受如是極苦也。
- **Việt:** Như có được chút ít điều lành từ kiếp trước dù được sanh làm người nhưng phải chịu nghèo khổ bệnh hoạn, mạng sống ngắn ngủi, điên khùng thất chí, đui điếc câm ngọng, ghẻ sài phong hủi, huyết mạch suy yếu, trăm ngàn vạn khổ trong nhiều đời, oan gia trái chủ đưa đến tự thân, thân tộc bỏ bê không thể kham nhẫn ấy cũng do nghiệp sát sâu dày nên phải chịu những nỗi khổ như vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 23 — Dòng TSV `463` | `bv_s12` | Trang `Vi:52-58|Zh:25-27` | Kiểu `1-1`
- **Hán:** 嗚呼！
- **Việt:** Than ôi!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 24 — Dòng TSV `495` | `bv_s14a` | Trang `Vi:61-62|Zh:28` | Kiểu `1-1`
- **Hán:** 行人既依勸發，永斷殺業、漸具眾戒，欲入三昧。
- **Việt:** Hành giả đã y vào khuyến phát, vĩnh viễn đoạn diệt nghiệp sát, dần dần trọn đủ các giới.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 25 — Dòng TSV `506` | `bv_s14a` | Trang `Vi:61-62|Zh:28` | Kiểu `1-1`
- **Hán:** 答：蓋其見異而行不莊故也。
- **Việt:** - Vì họ có dị kiến mà thực hành không trang trọng vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 26 — Dòng TSV `520` | `bv_s15` | Trang `Vi:64-67|Zh:28-29` | Kiểu `3-1`
- **Hán:** 行者既發此志，必使身心清淨入於道場。先當觀察，我及盡虛空界微塵剎海一切眾生，常在生死大海，歷劫不休飄零沈溺，於六道中無歸無救。若不令其普得解脫，何名正行？
- **Việt:** Hành giả đã phát chí nguyện đem cả thân tâm thanh tịnh vào đạo tràng, trước phải quán tưởng ta và tất cả chúng sanh cùng tận cả hư không giới vi trần sát hải hằng ở trong biển lớn sanh tử, nhiều kiếp không thôi, trôi nổi chìm đắm trong sáu nẻo luân hồi, không biết đường về, không ai cứu hộ, nếu không giúp cho tất cả được giải thoát thì sao gọi là chánh hạnh.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 27 — Dòng TSV `546` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `1-2`
- **Hán:** 答：大哉問也。
- **Việt:** Đáp: Lành thay! Lời hỏi hay.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 28 — Dòng TSV `571` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `2-1`
- **Hán:** 又當於未作務前，或先於佛前燒香一炷。或更不能，但隨手拈物為香，就先散之，至時但運想耳。
- **Việt:** Cần yếu là không nên cùng người nói chuyện nhiều, trước nhứt là việc tu niệm chưa xong nên đốt hương đèn, nếu không thể được thì lấy một vật làm hương đến trước hình tượng rải ra rồi vận tưởng vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 29 — Dòng TSV `583` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `1-1`
- **Hán:** 於淺信人不可遽然勸修，於深信人又不可不密啟之使其自肯。
- **Việt:** Đối với người tín tâm còn cạn không nên vội khuyên tu, với người tín tâm đã vững lại chẳng khích lệ để họ tự nhận định.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 30 — Dòng TSV `613` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `1-1`
- **Hán:** 又曰：某初聞是說，先所未聞，謂師但隨自意以垂其言。
- **Việt:** Đây là lần đầu mới nghe được những lời này, từ trước chưa từng được nghe.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 31 — Dòng TSV `620` | `bv_s17` | Trang `Vi:76-79|Zh:32-34` | Kiểu `1-1`
- **Hán:** 念佛法門嚴建道場之事，并供養儀式，及預治衣服鞋履、更衣沐浴、門頰出入、方便正修、禪誦懺禮等清淨法則，具如慈雲尊者懺儀等文，此不再具。
- **Việt:** Việc kiến lập đạo tràng pháp môn niệm Phật, nghi thức cúng dường, y phục và giày vớ sạch sẽ, cửa ra vào, phương tiện chánh tu, phép tắc tọa thiền, tụng niệm, sám hối, lễ bái v.v… có đủ trong nghi thức của đại sư Từ-Vân nên không chép ra đây.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 32 — Dòng TSV `648` | `bv_s17` | Trang `Vi:76-79|Zh:32-34` | Kiểu `1-1`
- **Hán:** 又此界相慎不可破，若破此界便為不祥，必使一眾道行難成多障。
- **Việt:** Phạm vi giới tướng này không được phá hủy, nếu phá phạm vi này sẽ có những điều không tốt làm cho sự tu tập khó thành và có nhiều chướng duyên.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 33 — Dòng TSV `677` | `bv_s18` | Trang `Vi:80-84|Zh:34-36` | Kiểu `2-1`
- **Hán:** 一切因果世界微塵，因心成體。若知諸法尚不離於眾生之心，豈離彌陀本體而願力有不遍處耶？
- **Việt:** Tất cả nhơn quả thế giới vi trần nhơn nơi tâm thành thể, nếu đã biết các pháp không lìa tâm há lại lìa bản thể Di-Đà mà nguyện lực có chỗ không đến sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 34 — Dòng TSV `687` | `bv_s18` | Trang `Vi:80-84|Zh:34-36` | Kiểu `2-1`
- **Hán:** 答：譬如有一惡逆之人罹於官禍，入獄之時，由彼一惡為因、眾過俱生，則必展轉累乎妻子父母親戚知識人等同受苦果。其善行人出獄之時亦復如是，豈不亦令同受苦者展轉生善，悉承佛力皆生樂處。
- **Việt:** Đáp: Ví như có người làm ác bị quan binh bắt giam vào ngục, do làm ác nên phát hiện nhiều tội khác, liên lụy đến vợ con cha mẹ thân thuộc buồn khổ, cũng vậy khi người có thiện nhơn ra khỏi địa ngục há lại không ảnh hưởng đến những người đồng thọ khổ được sanh vào thiện xứ và cũng nương vào Phật lực mà được sanh đến nơi an lạc.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 35 — Dòng TSV `718` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-2`
- **Hán:** 礙若無礙，則於道行尚可直進，何況得於自然無礙之境，道豈不可進哉？
- **Việt:** Chướng ngại đã không ngại thời đạo hạnh có thể thăng tiến. Đối cảnh đã như nhiên không ngại, đường đạo há không thể tăng tiến sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 36 — Dòng TSV `726` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-1`
- **Hán:** 行無魔則誓願不堅，
- **Việt:** Đạo hạnh không ma chướng thì thệ nguyện không kiên cố.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 37 — Dòng TSV `753` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-1`
- **Hán:** 以患難為解脫、
- **Việt:** Lấy hoạn nạn làm giải thoát.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 38 — Dòng TSV `784` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `2-1`
- **Hán:** 誠所謂列宿塵沙莫況其多也。或有半信不信猶豫不決之人，尚生彼國疑城邊地，何況正信行者哉？
- **Việt:** Còn có hạng người nửa tin nửa ngờ hay do dự vẫn được sanh vào ranh giới (biên địa) nơi nghi ngờ của cõi Cực-Lạc thay, huống là người có chánh tín tinh tấn thật hành ư!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 39 — Dòng TSV `801` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `1-1`
- **Hán:** 又當解隨大乘、行依小學，乃能合此三昧。
- **Việt:** Lại phải thông hiểu thừa, hạnh y vào tiểu thừa mới hiệp với tam muội này.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 40 — Dòng TSV `824` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `1-1`
- **Hán:** 佛言：最後惡世我法滅時，惟此教典多留百年，以度群有。
- **Việt:** Đức Phật nói: Đến thời kỳ ác thế tối hậu giáo pháp ta không còn, thì giáo điển này chỉ lưu lại thế gian trong khoảng một trăm năm để độ chúng sanh có cơ duyên.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 41 — Dòng TSV `832` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `1-1`
- **Hán:** 如昔有人，自於一生未曾修行，但能二次悉傾己有，平等一心建會勸人同念佛故，命終之時亦得往生，其事昭著。
- **Việt:** Xưa kia có người một đời chưa từng tu hành chỉ có hai việc mà đã có đủ, nhứt tâm bình đẳng lập hội khuyên người đồng niệm Phật, khi mạng chung cũng được vãng sanh, nhờ đó mà chiêu cảm.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 42 — Dòng TSV `851` | `bv_s21` | Trang `Vi:96-100|Zh:40-41` | Kiểu `1-1`
- **Hán:** 經云：若一日夜持沙彌戒持具足戒，即得往生。
- **Việt:** Kinh chép: Trong một ngày đêm giữ trọn giới sa di, trọn giới cụ túc cũng được vãng sanh.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 43 — Dòng TSV `878` | `bv_s21` | Trang `Vi:96-100|Zh:40-41` | Kiểu `3-1`
- **Hán:** 繼時問眾將散，忽有承上問意復作問曰：我聞淨土勸修之書，自古及今作者多矣。其辭義純善，悉應機宜，將遍於人間世。又依教得生者已廣，可謂義無餘蘊矣。
- **Việt:** Sau đó lại hỏi rằng: Xưa nay các sách khuyên tu Tịnh Độ rất nhiều, ý nghĩa lời văn rất hay, tất cả tùy theo căn cơ đã phổ biến khắp nơi, và y theo sự chỉ dạy người được vãng sanh rất nhiều, có thể nói là ý nghĩa thật rõ ràng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 44 — Dòng TSV `893` | `bv_s21` | Trang `Vi:96-100|Zh:40-41` | Kiểu `1-2`
- **Hán:** 子當以此三昧披究詳明，立大願行，直進於道求生淨土，慎毋更待臨行決別之際，愛境惜身，如生龜脫殼萬苦攢心而自悔焉。
- **Việt:** Ngươi nên lấy tam muội này mà suy nghĩ cho thật rõ, rồi lập đại hạnh nguyện thẳng tiến vào pháp cầu sanh Tịnh-Độ. Hãy cẩn thận đừng đợi đến đường cùng mới quyết chí, bấy giờ mến cảnh tiếc thân, như rùa bị lột mai muôn ngàn đau khổ hối tâm thì đã trể rồi vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 45 — Dòng TSV `926` | `bv_s22` | Trang `Vi:101-104|Zh:41-43` | Kiểu `4-1`
- **Hán:** 又稱佛屬口，惟論其功；念佛在心，乃彰其德。論功則在我不倦，彰德乃見佛現前，二義不同，優劣可見。口稱尚爾，況心念乎。
- **Việt:** Lại miệng niệm Phật là thuộc về công, tâm niệm Phật là sáng cho đức, công lao là chỉ cho ta không mỏi mệt, đức sáng ngời thì thấy Phật hiện tiền, hai nghĩa không đồng nhưng sự hơn kém đã thấy rõ, miệng niệm còn vậy huống là tâm niệm kết quả như thế nào?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 46 — Dòng TSV `945` | `bv_s23` | Trang `Vi:105-107|Zh:43-44` | Kiểu `1-1`
- **Hán:** 唐房翥因勸一人念佛，感動幽冥。
- **Việt:** Đời Đường Phòng-Chứ nhơn khuyến một người niệm Phật cảm động đến cõi u minh.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 47 — Dòng TSV `950` | `bv_s23` | Trang `Vi:105-107|Zh:43-44` | Kiểu `2-1`
- **Hán:** 石晉鳳翔僧智通、宋明州僧可久，觀智者遺文，一心修習亦爾，神遊淨土，見標名華座者。出定之後，悉如其言。
- **Việt:** Đời Thạch-Tấn Thích Trí-Thông tại Phụng Tường, đời Tống Thích Khả-Cửu tại Minh-Châu nhơn đọc sách của ngài Trí-Húc đại sư, nhứt tâm tu tập, trong định dạo cảnh Tây phương Tịnh độ thấy tên mình trên tòa sen, khi xuất định được kết quả như sở nguyện.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 48 — Dòng TSV `990` | `bv_s25` | Trang `Vi:111-115|Zh:46-48` | Kiểu `1-1`
- **Hán:** 汝又謂心本在胸。
- **Việt:** Lại nói tâm vốn ở trong ngực.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 49 — Dòng TSV `1001` | `bv_s25` | Trang `Vi:111-115|Zh:46-48` | Kiểu `2-1`
- **Hán:** 如是而求不離心故，故彼極樂彌陀相好現時，即自心顯。自心顯時，即彼佛現。
- **Việt:** Cầu mong như vậy không xa rời tâm thì tướng hảo A-Di-Đà ở cõi Cực Lạc liền hiển hiện nơi tự tâm, khi hiển hiện nơi tự tâm thời Phật hiện ra.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 50 — Dòng TSV `1027` | `bv_s25` | Trang `Vi:111-115|Zh:46-48` | Kiểu `1-1`
- **Hán:** 即精修是無修，非謂不修是無修也。
- **Việt:** Tức là tinh tế tu tập là không tu cũng chẳng phải bảo là chẳng tu là không tu.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 
