# Phiếu Chấm mẫu 50 Cặp — Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6)

- **Nguồn thành phẩm:** `DELIVERABLES_SUBMISSION/04_dong_hang/SACTUBACHTRUONGTHANHQUY_parallel.tsv` (`957` cặp)
- **Phương pháp rút mẫu:** Ngẫu nhiên phân tầng (`seed=2026`, `n=50` cặp).
- **Quy ước gắn nhãn vào cột `label` trong file `.tsv` (hoặc ngay dưới từng cặp):**
  - `OK`: Đúng nghĩa, đúng ranh giới (theo 7 tiêu chí Mục 6 `Guideline.pdf`).
  - `OMISSION`: Vế Việt bỏ sót ý quan trọng có ở vế Hán.
  - `ADDITION`: Vế Việt chứa thêm nội dung của câu khác hoặc chú thích thừa.
  - `MISSING`: Thiếu 1 vế (rỗng Hán hoặc rỗng Việt).

> **Mẹo chấm nhanh:** Bạn chỉ cần mở `bachtruong_50_pairs.tsv` (bằng Excel hoặc VS Code) để gõ nhãn `OK` / `OMISSION` / `ADDITION` vào cột `label`, sau đó chạy `python benchmark/manual_audit_sampler.py --summarize` để tự động tính bảng tỷ lệ lỗi!

---

### Mẫu 01 — Dòng TSV `4` | `q5_01_1136c18` | Trang `3-40` | Kiểu `6-2`
- **Hán:** 選日既定。則隔宿剃頭。頂心留髮(名曰周羅。梵語周羅。此云小結也)設戒師座几。與住持分手。几上安香燭手爐戒尺。
- **Việt:** Chọn ngày lành tháng tốt đã xong, tức cách ngày đó một đêm cạo đầu, tại đỉnh đầu (mỏ ác) chừa một chỏm tóc (cái vá) (gọi là chu-la, tiếng Phạn là chu-la có nghĩa là cái chỏm tóc nhỏ), phải bày trí tòa vị và ghế ngồi của giới sư. Tòa vị này cùng với tòa vị của trụ trì bày liệt hai bên đối diện nhau, trên bàn đặt hương – đèn cầy – lư hương nhỏ cầm tay và cây giới xích.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 02 — Dòng TSV `29` | `q5_01_1136c18` | Trang `3-40` | Kiểu `1-1`
- **Hán:** 就胡跪合掌。
- **Việt:** Tiếp theo đều quì mọp theo kiểu người Hồ, hai bàn tay chắp 10 ngón lại.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 03 — Dòng TSV `54` | `q5_01_1136c18` | Trang `3-40` | Kiểu `3-1`
- **Hán:** 本師持袈裟。亦有垂示法語。付袈裟置沙彌頂上。
- **Việt:** Bổn sư nâng ca-sa và cũng có thùy thị pháp ngữ kèm theo, đoạn cầm nếp ca-sa đặt lên đầu sa-di rồi lại đọc một bài kệ như sau: “To lớn thay y phục giải thoát, Y ruộng phước không có tướng hình.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 04 — Dòng TSV `73` | `q5_01_1136c18` | Trang `3-40` | Kiểu `1-1`
- **Hán:** 沙彌隨聲念。
- **Việt:** Sa-di nương tiếng của giới sư mà niệm theo, đại chúng cùng cất tiếng hòa theo.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 05 — Dòng TSV `79` | `q5_01_1136c18` | Trang `3-40` | Kiểu `1-1`
- **Hán:** 上來五支淨戒一一不得犯。
- **Việt:** Giới sư hỏi tiếp: “Năm tịnh giới nêu trên cái nào cũng không được vi phạm.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 06 — Dòng TSV `102` | `q5_01_1136c18` | Trang `3-40` | Kiểu `1-1`
- **Hán:** 男女有別草木無傷。
- **Việt:** (Thường ngày hành sự tiếp xúc), nên tuân thủ nguyên tắc nam nữ phải phân biệt, lại luôn ôm ấp lòng từ bi rộng lớn, không giết chóc cả sinh mạng của cây cỏ.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 07 — Dòng TSV `130` | `q5_01_1136c18` | Trang `3-40` | Kiểu `1-1`
- **Hán:** 初展云(蒙差授戒勉強祇承。人事荒疎有淹尊重。下情不勝惶恐之至)
- **Việt:** Bắt đầu là trải tọa cụ giập đầu lạy rồi nói: “Mong ơn tín nhiệm sai khiến trao giới cho sa-di, chúng con miễn cưỡng vâng lời đảm đương trọng nhiệm này, rốt lại do khả năng còn non kém, phụ lòng mong đợi của tôn trưởng, trong lòng thật không khỏi hết sức lo sợ”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 08 — Dòng TSV `145` | `q5_02_1138b28` | Trang `40-42` | Kiểu `5-1`
- **Hán:** 至期早粥遍食椎後。新戒參頭領眾入堂。聖僧前列問訊插香。大展三拜。不收坐具進云(某等獲廁僧倫攀附清眾此日參堂。下情不勝戰汗之至)
- **Việt:** Đến ngày, sau khi dộng chùy báo dùng cháo xong thì tham đầu của các sa-di mới thọ giới dẫn chúng sa-di vào pháp đường, đứng sắp hàng trước tượng Thánh tăng thăm hỏi vấn an rồi thắp hương, trải tọa cụ xuống nền đại triển giập đầu xuống đất lạy ba lạy, không cuốn tọa cụ lên, bước đến nói: “Chúng con ghé chân trộm dự làm tăng, bám víu vào chúng thanh tịnh, hôm nay tham đường, trong lòng không khỏi hết sức sợ sệt toát mồ hôi”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 09 — Dòng TSV `169` | `q5_04_1138c19` | Trang `45-48` | Kiểu `3-1`
- **Hán:** 故經云。精進持淨戒。猶如護明珠。
- **Việt:** Cho nên kinh nói: “Tinh tấn giữ gìn giới luật giống như bảo hộ ngọc sáng”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 10 — Dòng TSV `187` | `q5_10_1139a28` | Trang `55-58` | Kiểu `4-1`
- **Hán:** 梵云鉢多羅此云應量器。今略云鉢。又呼云鉢盂。即華梵兼名。
- **Việt:** Tiếng Phạn là bát-đa-la, có nghĩa là khí cụ lường thức ăn vừa phải, nay gọi tắt là bát hay cũng còn gọi là bát vu, tức là tên gọi cả tiếng Hoa lẫn tiếng Phạn.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 11 — Dòng TSV `204` | `q5_11_1139b18` | Trang `58-60` | Kiểu `2-1`
- **Hán:** 二股六環是迦葉佛製。四股十二環是釋迦佛製。
- **Việt:** Gậy có hai lóng sáu khoen là do Phật Ca-diếp chế ra, còn gậy có bốn lóng 12 khoen là do Phật Thích-ca Mâu-ni chế ra.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 12 — Dòng TSV `225` | `q5_16_1139c16` | Trang `64-68` | Kiểu `4-1`
- **Hán:** 慈覺大師賾公集經律凡三十一偈。文多不錄。末謂世云。濾羅難安多眾。
- **Việt:** Đại sư Từ Giác Tông Trách trưng tập kinh luật được 31 bài kệ, văn phần nhiều không chép ra đây, phần cuối chép rằng: “Túi lọc nước, khó an định đông người”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 13 — Dòng TSV `240` | `q5_18_1140a03` | Trang `68-71` | Kiểu `3-1`
- **Hán:** 右手携主杖。途中雲水相逢。彼此叉手朝揖而過。
- **Việt:** Tay phải chống gậy Thiền, trên đường các tăng hành cước du phương gặp nhau, hai bên chấp tay gật đầu vái chào mà đi qua.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 14 — Dòng TSV `252` | `q5_19_1140a14` | Trang `71-89` | Kiểu `2-1`
- **Hán:** 若欲禮拜住持。則放參後詣侍司相看如前禮。
- **Việt:** Nếu như có ý muốn tham bái trụ trì thì phải đợi sau khi bãi tham, cùng đến liêu thị giả bái phỏng, nghi thức cũng giống như bái phỏng tri khách trước đó.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 15 — Dòng TSV `264` | `q5_19_1140a14` | Trang `71-89` | Kiểu `1-2`
- **Hán:** 參頭云(和尚尊重)隨至侍司致謝云(有煩神用特此拜謝)歸旦過外下手排立。
- **Việt:** Trụ trì đưa tiễn mọi người ra khỏi tẩm đường. Tham đầu nói: “Hòa thượng khá nên tôn trọng”, liền đó cùng đến liêu của thị giả trí tạ rằng: “Cảm phiền sự cật lực giúp đỡ của sư nên xin bái tạ!”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 16 — Dòng TSV `285` | `q5_19_1140a14` | Trang `71-89` | Kiểu `4-1`
- **Hán:** 如求掛搭。參頭領眾回身。進住持前。稟云(某等生死事大無常迅速。久聞道風特來依附。伏望慈悲收錄)
- **Việt:** Nếu như có yêu cầu ghi tên lưu lại chùa đó thì ngay lúc đó tham đầu nên dẫn dắt các tăng du phương quay người lại đến trước mặt trụ trì bẩm báo: “Bọn chúng con thật rất cảm khái lẽ sanh tử là chuyện lớn, vô thường đến chóng vánh, từ xưa đã nghe đạo phong vang dội của Hòa thượng nên riêng đến nương tựa.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 17 — Dòng TSV `304` | `q5_20_1140c18` | Trang `89-92` | Kiểu `3-1`
- **Hán:** 參頭進云(請和尚趺坐)住持垂語參頭下語已。退步同眾問訊。插香展禮。
- **Việt:** Tham đầu tiến lên nói: “Thỉnh mời Hòa thượng phu tọa!”, Trụ trì ban pháp ngữ vắn tắt, tham đầu nêu ý đáp ngữ xong, lui bước cùng mọi người chào hỏi vấn an, thắp hương trải tọa cụ lạy đại lễ ba lạy hai lần.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 18 — Dòng TSV `329` | `q5_21_1141a01` | Trang `92-99` | Kiểu `1-1`
- **Hán:** 次詣諸頭首寮庫司。
- **Việt:** Kế đó cùng đến liêu đầu thủ, khố ty.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 19 — Dòng TSV `342` | `q5_23_1141b04` | Trang `100-102` | Kiểu `1-2`
- **Hán:** 住持躬起燒香復位立白云(某處西堂首座不棄來此同守寂寥。煩兩序勤舊同送歸寮)
- **Việt:** Trụ trì đích thân đứng lên đốt hương, quay trở về vị trí đứng bẩm bạch rằng: “Có vị thủ tọa Tây đường chùa mỗ không chê bỏ chùa ta đến đây cùng chia xẻ tịch liêu. Cảm phiền lưỡng tự, cần cựu cùng đưa về liêu!”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 20 — Dòng TSV `372` | `q5_27_1141c11` | Trang `108-119` | Kiểu `3-1`
- **Hán:** 侍者先期。取堂司戒臘簿。檢看新掛搭戒臘在上者一人為參頭。
- **Việt:** Trước hết, thị giả phải đem sổ bộ ghi tuổi lạp đại chúng ở đường ty kiểm tra tìm người có giới lạp cao trong nhóm mới đến một người làm tham đầu, một người làm phó tham đầu.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 21 — Dòng TSV `377` | `q5_27_1141c11` | Trang `108-119` | Kiểu `3-3`
- **Hán:** 收香錢足交侍者納方丈。就稟擬定何日謝掛搭。出榜報眾云(新歸堂兄弟來日粥罷。詣方丈謝掛搭今月日侍司某報)
- **Việt:** Hành giả mỗ của đường ty kính cẩn thông báo”. Thu tiền mua hương đủ số rồi giao thị giả nạp cho phương trượng cùng bẩm bạch định xem ngày nào cử hành lễ tạ ơn cho ghi tên ở lại chùa, xuất bảng báo với đại chúng rằng: “Các anh em mới vừa qui đường, ngày mai sau khi dùng cháo sáng xong, hãy đến thất phương trượng cử hành lễ đáp tạ ơn cho ghi tên! Ngày … tháng … thị ty mỗ thông báo”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 22 — Dòng TSV `410` | `q5_28_1142b05` | Trang `119-126` | Kiểu `1-1`
- **Hán:** 參頭與光伴對面位。
- **Việt:** Tham đầu cùng với các vị quang lâm bầu bạn ngồi đối diện.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 23 — Dòng TSV `424` | `q5_28_1142b05` | Trang `119-126` | Kiểu `2-1`
- **Hán:** 古法三日講行。令諸方多併作一日。
- **Việt:** Theo phép xưa thì cử hành ba ngày, nay các chùa phần nhiều đều cử hành có một ngày.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 24 — Dòng TSV `439` | `q5_29_1142c07` | Trang `126-132` | Kiểu `3-1`
- **Hán:** 住持頭首出堂。堂司行者右邊側立。伺候問訊。
- **Việt:** Khi trụ trì và đầu thủ rời tăng đường, hành giả đường ty đứng chờ bên mé phải cửa để thăm hỏi vấn an.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 25 — Dòng TSV `464` | `q5_30_1143a04` | Trang `132-137` | Kiểu `2-1`
- **Hán:** 出定之後常作方便。護持定力。
- **Việt:** Sau khi xuất định phải thường xuyên dùng phương tiện thủ đoạn xảo diệu, linh hoạt để bảo trì định lực.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 26 — Dòng TSV `479` | `q6_01_1143b12` | Trang `3-6` | Kiểu `2-1`
- **Hán:** 因汾州地寒昭公罷之。遂有放參之說。
- **Việt:** Vì đất Phần Châu lạnh lẽo nên ngài Thiện Chiêu mới bỏ việc đó, do đây mới có cách nói “Phóng tham”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 27 — Dòng TSV `501` | `q6_02_1143b24` | Trang `6-11` | Kiểu `3-1`
- **Hán:** 聖僧侍者牽堂內手巾轆轤。驚酣眠者。起洗面眾歸堂已。
- **Việt:** Lúc ấy, Thị giả làm hương đăng nhà Tổ đến kéo dây chuông trong Tăng đường, đánh thức những người ngủ say tỉnh giấc, dậy rửa mặt.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 28 — Dòng TSV `520` | `q6_04_1144a04` | Trang `12-15` | Kiểu `2-1`
- **Hán:** 知客知浴知殿化主堂主等位。在外堂下間。
- **Việt:** Các vị như Tri khách, Tri dục, Tri điện, Hóa chủ, Đường chủ, v. v. .. ngồi ở phía dưới bên ngoài Trai đường.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 29 — Dòng TSV `541` | `q6_07_1144b06` | Trang `17-52` | Kiểu `3-1`
- **Hán:** 原始要終從朝至暮。要免頭頭敗闕。直須一一遵行。
- **Việt:** Trong quy tắc ấy, từ đầu đến cuối, từ sáng đến tối, cần phải nhất nhất tuân hành để tránh mọi lỗi lầm sai trái.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 30 — Dòng TSV `564` | `q6_07_1144b06` | Trang `17-52` | Kiểu `4-1`
- **Hán:** 摺袈裟先摺搭手處後解環。不得以口銜袈裟。不得以頷勾袈裟。摺了亦當問訊而去。
- **Việt:** Xếp y ca-sa, trước tiên phải xếp góc vắt trên tay, sau đó mở vòng ra phía sau, không được dùng miệng ngậm y, không được dùng cằm kẹp y. Xếp xong, cũng nên nâng y ngang trán rồi mới đi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 31 — Dòng TSV `570` | `q6_07_1144b06` | Trang `17-52` | Kiểu `1-1`
- **Hán:** 開小靜方摺被抝枕子。
- **Việt:** Nghe bản báo hiệu mới xếp mền gối.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 32 — Dòng TSV `597` | `q6_07_1144b06` | Trang `17-52` | Kiểu `1-1`
- **Hán:** 古云(參差合掌不當胸。兩手交加插鼻中。拕履揭簾無疑細。嘔聲泄氣逞英雄)
- **Việt:** Người xưa nói rằng: “Tay chắp so le chẳng chính trung, Hai tay nhằm mũi nhét vào trong, Lê dép kéo rèm gây động chúng, Ho hen lớn tiếng tỏ anh hùng.”
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 33 — Dòng TSV `609` | `q6_07_1144b06` | Trang `17-52` | Kiểu `1-1`
- **Hán:** 如有菜滓安鉢後屏處。
- **Việt:** Nếu có thức ăn thừa cặn, phải để khuất sau bát.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 34 — Dòng TSV `643` | `q6_07_1144b06` | Trang `17-52` | Kiểu `2-1`
- **Hán:** 右手提水入廁。換鞋不得參差。
- **Việt:** Dùng tay phải xách nước vào nhà xí, đổi dép không được để so le.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 35 — Dòng TSV `663` | `q6_07_1144b06` | Trang `17-52` | Kiểu `2-1`
- **Hán:** 齋前不得洗衣。粥前齋前放參後不得開函櫃。
- **Việt:** Trước giờ thọ trai không được giặt y. Sau giờ xả thiền, trước buổi cháo sáng và cơm trưa không được mở tủ đựng thức ăn.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 36 — Dòng TSV `674` | `q6_07_1144b06` | Trang `17-52` | Kiểu `1-2`
- **Hán:** 古云(行須緩步習馬勝之威儀。語要低聲學波离之軌範)
- **Việt:** Người xưa nói: “Đi phải chậm rãi, tập theo oai nghi Mã Thắng. Nói phải nhỏ nhẹ, học theo chuẩn mực Ba-li.”
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 37 — Dòng TSV `694` | `q6_07_1144b06` | Trang `17-52` | Kiểu `2-1`
- **Hán:** 候首座開枕後。困重者就寢。
- **Việt:** Đợi sau khi Thủ tọa chuẩn bị mền gối, và mình đã quá mỏi mệt mới vào giường nghỉ.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 38 — Dòng TSV `718` | `q6_07_1144b06` | Trang `17-52` | Kiểu `3-1`
- **Hán:** 寒月向火先坐爐圈上。然後轉身正坐。揖上下肩。
- **Việt:** Tháng lạnh, đến bên lò sưởi đầu tiên hơ lửa, sau đó ngồi ngay ngắn lại, xá chào mọi người hai bên.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 39 — Dòng TSV `728` | `q6_08_1146b10` | Trang `52-66` | Kiểu `1-1`
- **Hán:** 調和眾僧故有維那。
- **Việt:** Điều hòa chúng Tăng thì có Duy-na.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 40 — Dòng TSV `761` | `q6_08_1146b10` | Trang `52-66` | Kiểu `2-1`
- **Hán:** 寬而易從簡而易事。所以報淨人也。
- **Việt:** Khoan dung mà dễ phục tùng, giản dị mà dễ phụng sự, là để báo đáp công lao của Tịnh nhân.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 41 — Dòng TSV `772` | `q6_08_1146b10` | Trang `52-66` | Kiểu `2-1`
- **Hán:** 六味不精三德不給。非典座所以奉眾也。
- **Việt:** Sáu vị không tinh thuần, ba đức không cung cấp, thì đó chẳng phải là Điển tọa phụng sự Tăng chúng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 42 — Dòng TSV `782` | `q6_08_1146b10` | Trang `52-66` | Kiểu `4-2`
- **Hán:** 臨財不公宣力不盡。非街坊化主所以供眾也。地有遺利人無全功。非園頭磨頭莊主所以代眾也。
- **Việt:** Chia của không công bằng, không toàn tâm toàn lực, đó chẳng phải là Nhai phường, Hóa chủ cúng dường chúng Tăng. Đất đai nhiều màu mỡ, mà canh tác chểnh mảng, đó chẳng phải là Viên đầu, Ma đầu, Trang chủ đại lao cho Tăng chúng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 43 — Dòng TSV `813` | `q6_08_1146b10` | Trang `52-66` | Kiểu `1-1`
- **Hán:** 一朝歸眾何面相看。
- **Việt:** Một ngày kia về với Tăng chúng, mặt mũi nào mà nhìn lại nhau.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 44 — Dòng TSV `832` | `q6_08_1146b10` | Trang `52-66` | Kiểu `5-1`
- **Hán:** 若欲道風不墜。佛日長明。壯祖域之光輝。補皇朝之聖化。願以斯文為龜鏡焉。
- **Việt:** Nếu muốn đạo phong không suy thối, mặt trời Phật sáng mãi, làm rạng rỡ chốn tông môn, đền ơn giáo hóa triều đình, xin dùng bài văn này làm khuôn mẫu.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 45 — Dòng TSV `855` | `q6_10_1147c08` | Trang `71-77` | Kiểu `4-1`
- **Hán:** 安排浴亡浴畢。淨髮拭浴衣被。酌量俵浴亡人。手巾與淨髮人。
- **Việt:** Sau khi tắm xong, cạo tóc và giặt giũ mền gối, rồi cân nhắc mà biếu những thứ ấy cho người tắm, còn khăn tay thì biếu cho người cạo tóc.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 46 — Dòng TSV `873` | `q6_11_1148a06` | Trang `77-79` | Kiểu `1-1`
- **Hán:** 請頭首禮同。
- **Việt:** Nghi lễ mời Đầu thủ cũng làm như thế.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 47 — Dòng TSV `882` | `q6_12_1148a16` | Trang `79-80` | Kiểu `1-1`
- **Hán:** 依價於抽分錢內准。
- **Việt:** Theo thanh qui, số tiền bán được các di vật phải dành một phần ba cho chùa.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 48 — Dòng TSV `911` | `q6_14_1148b18` | Trang `85-89` | Kiểu `1-1`
- **Hán:** 行者鳴鈸擡龕出山門首。
- **Việt:** Hành giả đánh chập chõa dẫn đầu khiêng quan tài ra ngoài cổng chùa.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 49 — Dòng TSV `937` | `q6_16_1148c18` | Trang `91-97` | Kiểu `4-2`
- **Hán:** 付與行者。捧呈兩序。維那解袈裟安磬中。却換掛絡。
- **Việt:** Lại đánh một tiếng khánh, giao độ điệp đó cho hành giả, hành giả đem đến trình lên Lưỡng tự. Duy-na lấy các ca-sa trong thùng ra, tháo các dây buộc.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 50 — Dòng TSV `955` | `q6_17_1149a20` | Trang `97-99` | Kiểu `2-2`
- **Hán:** 維那舉大悲呪。回向云(上來諷經功德。奉為圓寂某上座入塔之次莊嚴報地。十方云云)
- **Việt:** Sau khi di cốt đã đặt vào bảo tháp, Tri sự phong tỏa tháp, Duy-na cử tụng chú Đại bi và hồi hướng: “Nguyện đem những công đức tụng kinh từ trước đến nay hồi hướng cho Thượng tọa mỗ giáp vừa viên tịch, sau lễ nhập tháp sẽ sinh về cảnh giới trang nghiêm. Nam mô thập phương…”.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 
