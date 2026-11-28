# Phiếu Chấm mẫu 50 Cặp — Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974)

- **Nguồn thành phẩm:** `DELIVERABLES_BAOVUONG/04_dong_hang/BAOVUONGTAMMUOI_parallel.tsv` (`1,029` cặp)
- **Phương pháp rút mẫu:** Ngẫu nhiên phân tầng (`seed=2026`, `n=50` cặp).
- **Quy ước gắn nhãn vào cột `label` trong file `.tsv` (hoặc ngay dưới từng cặp):**
  - `OK`: Đúng nghĩa, đúng ranh giới (theo 7 tiêu chí Mục 6 `Guideline.pdf`).
  - `OMISSION`: Vế Việt bỏ sót ý quan trọng có ở vế Hán.
  - `ADDITION`: Vế Việt chứa thêm nội dung của câu khác hoặc chú thích thừa.
  - `MISSING`: Thiếu 1 vế (rỗng Hán hoặc rỗng Việt).

> **Mẹo chấm nhanh:** Bạn chỉ cần mở `baovuong_50_pairs.tsv` (bằng Excel hoặc VS Code) để gõ nhãn `OK` / `OMISSION` / `ADDITION` vào cột `label`, sau đó chạy `python benchmark/manual_audit_sampler.py --summarize` để tự động tính bảng tỷ lệ lỗi!

---

### Mẫu 01 — Dòng TSV `2` | `bv_s01` | Trang `Vi:6-7|Zh:6` | Kiểu `2-3`
- **Hán:** 而世之迷義徇名者，見有五逆眾惡十念往生之說，反以為專攝凡劣、但化鈍根，可謂昧佛妙旨、謗讟深經矣。予因慨末世行人多疑多障、難悟難開，于此深妙法門，非著事而忘理，必執理而撥事，著事者猶堪作下品生因，執理者竟淪于惡取空見。
- **Việt:** Người đời chấp danh không hiểu lý, nghe những kẻ ngũ nghịch nhiều tội chỉ cần mười niệm cũng được vãng sanh nên cho là chuyên nhiếp những kẻ phàm liệt độn căn, đó là mê lầm diệu chỉ của Phật, hủy báng thâm kinh vậy. Tôi nhơn thấy hành nhơn đời mạt pháp nhiều nghi, nhiều chướng khó ngộ khó khai với pháp môn thâm diệu, nếu không trước sự bỏ lý thì cũng chấp lý bỏ sự; đắm sự còn có cơ sanh vào hạ phẩm. chấp lý thì sẽ lạc vào ác thú không kiến, nếu đã rơi vào đó rồi thì thẳng đến hố sâu thăm thẳm khó có đường ra.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 02 — Dòng TSV `30` | `bv_s03` | Trang `Vi:9-12|Zh:7-9` | Kiểu `1-1`
- **Hán:** 其所說法，三世十方依正色心融通無礙，及勸精進，如佛音聲等無有異。
- **Việt:** Những lời pháp ấy ba đời mười phương y chánh sắc thân dung thông không ngại, và khuyên tinh tấn như Phật nói không khác.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 03 — Dòng TSV `52` | `bv_s03` | Trang `Vi:9-12|Zh:7-9` | Kiểu `1-1`
- **Hán:** 今正是時，目睛不瞬，垂臂待我，已歷十劫。
- **Việt:** Vì cứu độ chúng sanh nên lập trăm ngàn phương tiện, hằng đưa tay rõi mắt đợi chờ chúng ta đã mười đại kiếp.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 04 — Dòng TSV `76` | `bv_s04` | Trang `Vi:13-18|Zh:9-12` | Kiểu `1-1`
- **Hán:** 妄心無體，焉得名為惟心本性之佛耶？
- **Việt:** Không nên đem vọng tâm mà cầu vì vọng tâm không tự thể thì làm sao bảo là duy tâm Tịnh-độ, Di-Đà tại bản tánh được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 05 — Dòng TSV `86` | `bv_s04` | Trang `Vi:13-18|Zh:9-12` | Kiểu `2-2`
- **Hán:** 故知從真心妄心求者，其別若是，論時則何啻日劫相倍、論處則何但天地懸殊。論體，真則圓裹十虛，妄則居於身內。
- **Việt:** Như vậy thấy rõ sự sai biệt trong sự cầu sanh của chơn tâm và vọng tâm. Nói về thời gian thì biết bao giờ mới được, về nơi chốn thì biết đâu mà đến, về thể thì hoàn toàn không, dụng thì thật có thể rời khỏi Ta-bà thoát ly sanh tử không?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 06 — Dòng TSV `117` | `bv_s05` | Trang `Vi:19-22|Zh:12-13` | Kiểu `2-1`
- **Hán:** 淨土既有，生理昭然。何故初機執指為月；
- **Việt:** Tịnh-độ thật có sanh lý rõ ràng lẽ gì hạng sơ cơ chấp ngón tay là mặt trăng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 07 — Dòng TSV `140` | `bv_s05` | Trang `Vi:19-22|Zh:12-13` | Kiểu `1-2`
- **Hán:** 又東方西方理本一體，彼佛國土非但境勝，其佛現在能除愆罪，心必清淨、聖地可階，故必遠勝娑婆，須求生也。
- **Việt:** Lại phương Đông phương Tây lý vốn nhứt thể, cõi nước đức Phật kia không những chỉ có thắng cảnh, lại có Phật hiện tiền có thể giúp trừ các tội khiên, tâm trở nên thanh tịnh nên có thể bước lên Thánh địa. Nếu đã quyết chí rời cõi Ta bà thì cần phải cầu sanh vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 08 — Dòng TSV `153` | `bv_s05` | Trang `Vi:19-22|Zh:12-13` | Kiểu `1-1`
- **Hán:** 蓋大師所說反勸也，諸祖所談順讚也，非順則無以啟進修之路，非反則不顯圓頓之修。
- **Việt:** Luận rằng những lời của Đại sư là để phản khuyến, những thuyết giảng chư Tổ là thuận tán, không thuận thì không do đâu để sách tấn trên đường tu tập, không phản thì không biểu lộ được lý viên đốn trong sự tu hành.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 09 — Dòng TSV `179` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `2-1`
- **Hán:** 既然修因不同，是故感果差降。今亦觀者，為令行人識別三品優劣，捨於中下而修習上品往生故也。
- **Việt:** Vì sự tu nhơn không đồng nên cảm quả có sai biệt cao thấp, pháp tu quán đó là muốn cho hành nhơn nhận thức sự thắng liệt của ba bậc mà bỏ bậc trung và hạ, chuyên lo tu tập để được sanh vào thượng phẩm.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 10 — Dòng TSV `191` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `1-1`
- **Hán:** 若修前諸觀，心得流利、觀已宏深，則可稱彼毫量而觀，使八萬相好自然皆現。
- **Việt:** Nếu tâm đã thông suốt trước tu các pháp quán, khi quán đã thâm sâu thì cũng xứng với pháp quán tướng bạch hào, tám vạn bốn ngàn tướng hảo tự nhiên hiện rõ.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 11 — Dòng TSV `219` | `bv_s06` | Trang `Vi:23-30|Zh:13-16` | Kiểu `1-1`
- **Hán:** 即中之空假名作，則能破三惑、立三法，故感他佛三身圓應，能成我心三身當果。
- **Việt:** Do đó phá được tam hoặc lập tam pháp, cảm ứng đến tam thân Phật, khiến tâm ta được quả tam thân.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 12 — Dòng TSV `242` | `bv_s07` | Trang `Vi:31-35|Zh:17-18` | Kiểu `1-1`
- **Hán:** 若不以此諦理，事事之中正念觀察使勝行有歸，則於大乘圓頓之道不能開顯。
- **Việt:** Nếu chẳng hiệp đế lý thì trong sự sự chánh niệm quán sát thắng hạnh đạt quả đối với đại thừa viên đốn không thể hiển khai ư!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 13 — Dòng TSV `249` | `bv_s07` | Trang `Vi:31-35|Zh:17-18` | Kiểu `1-1`
- **Hán:** 因是義故，則道場中六根所對香華燈燭、勝旛寶蓋、一切供具，乃至衣服、臥具、飲食、醫藥、諸受用具，一色一香及一微塵，無非三昧、無非法門，皆能使人發乎妙解悟心證聖。
- **Việt:** Khi tại đạo tràng sáu căn tiếp xúc với các vật phẩm cúng dường như hương hoa đèn sáng tràng phan bảo cái, cho đến các vật thọ dụng như: y phục, ngọa cụ, y dược, ẩm thực … nhứt sắc nhứt hương cả đến một bụi trần không phải là pháp môn ư?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 14 — Dòng TSV `288` | `bv_s08` | Trang `Vi:36-40|Zh:18-20` | Kiểu `1-1`
- **Hán:** 又云：寧可說有如須彌山，不可說無如芥子許。
- **Việt:** Lại nói rằng: Há có thể nói có như núi tu-di, chứ không thể nói không như hạt cải được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 15 — Dòng TSV `297` | `bv_s08` | Trang `Vi:36-40|Zh:18-20` | Kiểu `1-1`
- **Hán:** 今為其後者，不識先人之方便，更喫彼已吐之唾，一向謬謂拆佛殿燒木佛是究道之行，可謂顛倒。
- **Việt:** Kẻ hậu học ngày nay không hiểu đó là phương tiện của các bậc tiền bối, lại đi liếm nước miếng người xưa rồi chẻ tượng Phật trong bảo điện làm củi cho là hành đạo cứu cánh, thật là điên đảo!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 16 — Dòng TSV `324` | `bv_s09a` | Trang `Vi:41-43|Zh:20-21` | Kiểu `1-1`
- **Hán:** 今詳其見，彼謂參禪雖妙而難，如造萬間大廈；
- **Việt:** Nay đã rõ tham thiền tuy vi diệu nhưng khó, như làm một cái nhà vạn phòng;
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 17 — Dòng TSV `341` | `bv_s09a` | Trang `Vi:41-43|Zh:20-21` | Kiểu `1-1`
- **Hán:** 又佛所依境，有諸寶池地樹幢網欄臺鈴旛華水等一切莊嚴，此為國土。
- **Việt:** Cảnh giới sở y của đức Phật ấy có ao báu, đất báu, cây báu, tràng phan, lưới võng, lan can, lầu các, linh khánh, hoa nước v.v… tất cả đều trang nghiêm, đó là quốc độ.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 18 — Dòng TSV `353` | `bv_s09b` | Trang `Vi:43-44|Zh:21-22` | Kiểu `1-1`
- **Hán:** 又況時無先後，何嫌鈍根？
- **Việt:** Lại nữa thời gian không có trước sau sao lại sợ là độn căn.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 19 — Dòng TSV `377` | `bv_s10` | Trang `Vi:45-48|Zh:22-23` | Kiểu `1-1`
- **Hán:** 若於此折門不能修行、厭離不深，則娑婆業繫不脫。
- **Việt:** Với những lời chê trách trên nếu chẳng lo tu tập, tâm chán bỏ không kiên cố thì các nghiệp ràng buộc ở cõi Ta-bà này không mong gì thoát khỏi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 20 — Dòng TSV `405` | `bv_s11` | Trang `Vi:49-51|Zh:23-24` | Kiểu `2-1`
- **Hán:** 今且以人處竪修論之。彼神仙之黨未離空地，尚不易至，況彼天乎。
- **Việt:** Nay vì người mà lập pháp tu, hạng thần tiên mong lên không giới còn không dễ huống là đến các thiên giới.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 21 — Dòng TSV `416` | `bv_s12` | Trang `Vi:52-58|Zh:25-27` | Kiểu `1-1`
- **Hán:** 相國裴公美休甞著《圓覺經疏序》，其略曰：夫血氣之屬必有知，凡有知者必同體，所謂真淨明妙、虛徹靈通，卓然而獨存者也。
- **Việt:** Lời tựa Kinh Viên Giác sớ do tướng công Bùi Mỹ Hưu trước tác có lược chép: Phàm vật gì có huyết khí đều có sự biết, đã có sự biết tất cùng một thể là chơn tịnh minh diệu hư triệt linh thông, tất nhiên muốn sống còn.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 22 — Dòng TSV `447` | `bv_s12` | Trang `Vi:52-58|Zh:25-27` | Kiểu `1-1`
- **Hán:** 老子曰：馳騁田獵令人心發狂。
- **Việt:** Lão tử nói: “Mưu cầu săn bắn sẽ làm loạn tâm”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 23 — Dòng TSV `453` | `bv_s12` | Trang `Vi:52-58|Zh:25-27` | Kiểu `6-1`
- **Hán:** 又況異類亦有仁心，理不可殺。羔羊跪乳、慈鳥返哺，有行孝之禮。胡犬護主、獬豸不屈，有忠直之能。蜂蟻君臣、鴛鴦夫婦、雁行兄弟、嚶鳴友朋。觀彼群生，與人何異？人雖至靈，反不能推同體之慈以及含識，更殺彼命以養一己，可謂靈乎？
- **Việt:** Phương chi loài vật cũng có tâm nhân nghĩa, theo lý thì không nên giết, như dê còn giữ lễ quỳ, quạ còn mớm mồi lại, loài vật còn giữ hiếu lễ, loài chó còn biết bảo vệ chủ, loài giải trại có khả năng trung trực không chịu khuất phục, ong kiến còn có chúa tôi, chim oan ương còn có nghĩa phu thê, nhạn bay có thứ tự biểu hiện huynh đệ, loài vật đó với người đâu có khác, con người tuy là tinh anh nhưng không chút từ tâm bằng loài vật lại giết chúng để cung dưỡng tự thân, như thế bảo là tinh anh sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 24 — Dòng TSV `476` | `bv_s12` | Trang `Vi:52-58|Zh:25-27` | Kiểu `1-1`
- **Hán:** 若我出家之子欲修念佛三昧，正欲清淨三業、解冤釋結、生於淨土，豈可不斷殺食，於臨終時而自障乎？
- **Việt:** Chúng ta những hàng xuất gia muốn tu niệm Phật tam muội chính là muốn ba nghiệp thanh tịnh giải thoát sanh tử sanh về Tịnh-Độ, há có thể không đoạn tuyệt sát sanh, để đến khi mạng chung còn có sự chướng ngại sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 25 — Dòng TSV `494` | `bv_s14a` | Trang `Vi:61-62|Zh:28` | Kiểu `2-2`
- **Hán:** 行人既依勸發，永斷殺業、漸具眾戒，欲入三昧。於三昧中，或被一切強軟二魔內外惑亂，行有退轉者，則當堅強其志，重加精進，如金剛幢不可摧毀，如須彌盧不可搖動，如彼大海眾毒莫壞。
- **Việt:** Hành giả đã y vào khuyến phát, vĩnh viễn đoạn diệt nghiệp sát, dần dần trọn đủ các giới. Muốn chứng nhập tam muội, ở trong tam muội hoặc bị hai loại ma mạnh, yếu, trong, ngoài quấy loạn làm cho thối chuyển, nên phải kiên cường ý chí nỗ lực tinh tấn như tràng phan kim cang không thể xô ngã, như núi tu-di không thể lay động, như biển cả các độc không hại được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 26 — Dòng TSV `529` | `bv_s15` | Trang `Vi:64-67|Zh:28-29` | Kiểu `1-1`
- **Hán:** 如經有云：不可以少善根福德因緣得生彼國。
- **Việt:** Như kinh nói: “Chẳng thể do chút ít phước đức, nhơn duyên lành mà được sanh về nước ấy”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 27 — Dòng TSV `554` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `2-1`
- **Hán:** 問：三昧既須一心，人事則有萬緒。且如何修行，佛事世事不相妨礙？
- **Việt:** Hỏi: Tam muội cần phải nhứt tâm, thế sự có nghìn mối, vậy thật hành Phật sự hay thế sự chẳng có điều phương ngại sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 28 — Dòng TSV `573` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `1-1`
- **Hán:** 行者既為生死事大，豈可隨於懈怠而恣睡眠？
- **Việt:** Hành giả đã vì sanh tử là việc lớn há lại giải đải tự ý ngủ nghỉ, dù trời nóng bức hay giá lạnh, đều phải cẩn thận.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 29 — Dòng TSV `579` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `2-2`
- **Hán:** 又若於作務之時，事訖身間，不拘其懺多少，乃至一句一拜未圓，即當連音隨誦，至彼佛前身禮圓滿。若於佛前端禮之時，忽有他事急為，亦不拘懺多少，乃至一句一拜未圓，即當隨所作處想禮圓滿，切不可入懺未多而重起懺。
- **Việt:** Lại nếu trong khi làm việc, khi xong việc được rảnh, đừng nghĩ việc bái sám nhiều ít, cho đến một câu một lạy nếu chưa đủ thì nên khởi tâm tùy tụng, đến khi được đến trước hình tượng hãy lễ bái cho viên mãn. Nếu trong khi đang hành trì bổng có việc cần gấp, không nên vì sự bái sám chưa xong mà phó mặc, phải đi giải quyết cho xong, rồi ở chỗ làm tìm dịp thuận tiện mà tưởng lễ cho đủ.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 30 — Dòng TSV `616` | `bv_s16` | Trang `Vi:68-75|Zh:30-32` | Kiểu `1-1`
- **Hán:** 其客名行一，字志西，自言曾讀智覺禪師《萬善同歸集》甚熟，後遊廬山，見始祖遠公遺跡，因發願念佛云。
- **Việt:** Vị khách đó tên là Hạnh-Nhất tự Chí-Tây tự thưa: Tôi đã đọc kỷ tập “Vạn thiện đồng quy” của ngài Trí-Giác Thiền sư, sau đến Lô-Sơn được xem “Di tích nhơn duyên nguyện niệm Phật Vân” của thỉ tổ Viễn-Công.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 31 — Dòng TSV `624` | `bv_s17` | Trang `Vi:76-79|Zh:32-34` | Kiểu `1-1`
- **Hán:** 儀云：不得剎那念世五欲。
- **Việt:** Trong nghi quỷ nói rằng: Dù một sát na cũng không được nhớ tưởng ngũ dục.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 32 — Dòng TSV `645` | `bv_s17` | Trang `Vi:76-79|Zh:32-34` | Kiểu `1-1`
- **Hán:** 又此界相慎不可破，若破此界便為不祥，必使一眾道行難成多障。
- **Việt:** Phạm vi giới tướng này không được phá hủy, nếu phá phạm vi này sẽ có những điều không tốt làm cho sự tu tập khó thành và có nhiều chướng duyên.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 33 — Dòng TSV `662` | `bv_s18` | Trang `Vi:80-84|Zh:34-36` | Kiểu `1-1`
- **Hán:** 阿彌陀佛慈悲願力遍周法界普接眾生，作大攝受，不令漏失。
- **Việt:** Nguyện lực từ bi của đức A-Di-Đà tỏa khắp pháp giới tiếp độ chúng sanh, nhiếp thọ tất cả chẳng bỏ rơi ai.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 34 — Dòng TSV `699` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-1`
- **Hán:** 我今既為釋迦之子，不以力爭，坐令法界群有永失慧目，甚於割切身肉也。
- **Việt:** Ta nay xưng là con Phật Thích-Ca không chịu gắng sức, điềm nhiên tọa thị khiến cho pháp giới quần sanh vĩnh viễn mất đi huệ mục, thật đáng cắt bỏ thân mạng này vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 35 — Dòng TSV `701` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-1`
- **Hán:** 人雖不故願於礙，但於此間或不得已，有一切障礙現前之時，俾我身心先居礙中，而眾魔諸惡障礙之境不能侵我、不能障我。
- **Việt:** Con người tuy không mong chướng ngại, chỉ trong thời gian hoặc bất đắc dĩ, khi có những chướng ngại hiện đến khiến thân tâm ta đối với sự chướng ngại ấy, các ma cảnh ác chướng không thể tổn hại được, không ngăn cản được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 36 — Dòng TSV `738` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-1`
- **Hán:** 內自矜必執我之是，
- **Việt:** Tự kiêu căn sanh tướng chấp ngã.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 37 — Dòng TSV `749` | `bv_s19` | Trang `Vi:85-88|Zh:36-37` | Kiểu `1-1`
- **Hán:** 是故大聖化人，以病苦為良藥、
- **Việt:** Cho nên đức Phật dạy: Lấy bệnh khổ làm thuốc hay.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 38 — Dòng TSV `782` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `1-1`
- **Hán:** 傳記所載萬不及一，自古及今咸受其賜，豈筆舌所能盡述。
- **Việt:** Truyện ký ghi lại chỉ là một phần vạn, từ xưa đến nay nhận được ân lành không lời nào bút nào diễn tả hết được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 39 — Dòng TSV `794` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `2-2`
- **Hán:** 嗟今之人，或有修而無効者，蓋彼信根淺薄、因地不真，未曾立行先欲人知，內則自矜、外欲顯曜，使人恭敬供養冀有所得。甚至妄言得見淨境，或見小境及夢中善相，未識是非先欲明說。
- **Việt:** Người đời nay tuy có tu mà không ứng nghiệm vì lòng tin chưa sâu, nhơn địa không tinh thành chưa từng lập hạnh. Trước muốn mọi người biết, trong tự khoe mình, ngoài muốn hiển lộ vẽ trang trọng để mọi người cung kính cúng dường mong có sở đắc, thậm chí dối nói đã thấy tịnh cảnh hoặc thấy tiểu cảnh, mộng thấy thiện tướng, không biết phải quấy mà muốn khoe khoang.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 40 — Dòng TSV `807` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `1-2`
- **Hán:** 若人能依教誡但行此行，尚能利益無量冤業眾生，何況父母師長、法門眷屬、兄弟姊妹，及平日中解我患難、提挈我者不得其利？
- **Việt:** Nếu y theo sự chỉ giáo mà thật hành hạnh này, người có vô lượng oan nghiệp còn được lợi lạc, đối với cha mẹ, sư trưởng, quyến thuộc, anh em chị em còn tự thoát khỏi ách nạn. Như vậy đối với mình không có lợi hay sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 41 — Dòng TSV `824` | `bv_s20` | Trang `Vi:89-95|Zh:37-40` | Kiểu `2-1`
- **Hán:** 是故集彼禪教淨土諸文及諸經卷，取其極深至要之義述作此說，類以成編，流布世間，斥邪顯正。普願法界眾生，於此說中一見開解了悟真心，知彌陀依正還在西方，達西方依正不離本性，但含識者皆同往生，悉深入其階位也。
- **Việt:** Nên phải gom các kinh sách văn thơ của thiền tịnh, lấy nghĩa lý sâu xa chí yếu trước thuật lời này, phân thành chương mục lưu bố cho đời, bài tà hiển chánh, nguyện chúng sanh khắp pháp giới đối với thuyết này được kiến giải liễu ngộ chơn tâm, nhận thức y chánh của đức A-Di-Đà thật tại phương Tây, thấu đạt y chánh Tây phương không lìa bổn tánh, tất cả hàm thức đồng được vãng sanh thâm nhập phẩm vị vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 42 — Dòng TSV `854` | `bv_s21` | Trang `Vi:96-100|Zh:40-41` | Kiểu `1-1`
- **Hán:** 何謂為行？
- **Việt:** Thế nào gọi là hạnh?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 43 — Dòng TSV `883` | `bv_s21` | Trang `Vi:96-100|Zh:40-41` | Kiểu `1-1`
- **Hán:** 又彼聖賢之書雖則山高海積，泯滅者多，後學機遲卒難尋究，是故於彼廣文中摘其精華簡要之義，急欲解當世之惑。
- **Việt:** Lại sách của Thánh Hiền tuy nhiều như núi nhưng phần nhiều hầu như bị tiêu hủy, lại thêm căn cơ của người hậu học chậm lụt muốn tìm nghĩa thiết yếu tinh hoa để nghiên cứu rất là khó khăn trong số văn sách quảng bát ấy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 44 — Dòng TSV `903` | `bv_s22` | Trang `Vi:101-104|Zh:41-43` | Kiểu `1-1`
- **Hán:** 故雖念佛滅罪，未得生者，其義如是。
- **Việt:** Cho nên tuy niệm Phật diệt tội chưa sanh về là nghĩa như thế.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 45 — Dòng TSV `921` | `bv_s22` | Trang `Vi:101-104|Zh:41-43` | Kiểu `2-1`
- **Hán:** 經云：一稱南無佛，皆已成佛道。是斯說之明證也。
- **Việt:** Nên kinh nói: “Nhứt xưng Nam Mô Phật, giai dĩ thành Phật đạo”, (một lần xưng Nam Mô Phật đều đã thành Phật đạo), đúng theo lời này để minh chứng vậy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 46 — Dòng TSV `931` | `bv_s23` | Trang `Vi:105-107|Zh:43-44` | Kiểu `1-1`
- **Hán:** 抗即見淨土在西屋間，良久而化。
- **Việt:** Ông Trương-Kháng nói ta thấy cõi Tây-phương Tịnh-Độ chỉ ở bên phía Tây mái nhà này giây lát yên lặng mà vãng sanh.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 47 — Dòng TSV `964` | `bv_s24a` | Trang `Vi:108-109|Zh:44` | Kiểu `2-2`
- **Hán:** 以此根身，即於一切眾生之前，盡未來際不生疲厭，供養恭敬如事世尊，五體投地胡跪合掌，志心奉勸。勸以偈曰：
- **Việt:** Xin đem căn thân này vì tất cả chúng sanh cùng tận đời vị lai cúng dường kính lễ thừa sự đức Thế Tôn không sanh lòng mỏi mệt. Xin đem năm vóc sát đất, quỳ thẳng chấp tay hết lòng khuyến thỉnh, thưa rằng:
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 48 — Dòng TSV `975` | `bv_s24b_gatha` | Trang `Vi:109|Zh:44` | Kiểu `1-1`
- **Hán:** 光明欲發蓮華開，
- **Việt:** Quang minh chiếu đến hoa sen nở
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 49 — Dòng TSV `1003` | `bv_s25` | Trang `Vi:111-115|Zh:46-48` | Kiểu `1-1`
- **Hán:** 一分其境，便以極樂為外，教人不必求生。
- **Việt:** Hạng nói về cảnh thì cho Cực-Lạc thuộc phần ngoại nên bất tất cầu sanh;
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 50 — Dòng TSV `1027` | `bv_s25` | Trang `Vi:111-115|Zh:46-48` | Kiểu `1-2`
- **Hán:** 今念人命無常、轉息來世，又況塵事連環如鉤鎖不斷，若不能於是事縈心塵勞欝結時，及正當得志歇手不得處，一割割斷，起願立行，盡力一跳，焉得應念生彼？
- **Việt:** Nay nên nghĩ mạng người vô thường, dứt hơi thở là sang đời khác, lại nữa thế sự tuần hoàn như vòng xích không dứt, nếu đối việc không vừa lòng phải nhọc tâm khổ trí đâm hờn trách sự đời, cho đến nếu đắc chí vừa lòng, xong rồi cũng chẳng được gì. Một khi quyết dứt thì nên đứt đoạn khởi hạnh lập nguyện tận lực vượt lên đúng với tâm niệm sanh về Cực-Lạc.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 
