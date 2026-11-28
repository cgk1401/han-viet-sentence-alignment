# Phiếu Chấm mẫu 50 Cặp — Bàng Cư Sĩ Ngữ Lục (X69n1336)

- **Nguồn thành phẩm:** `DELIVERABLES_BANGCUSI/04_dong_hang/BANGCUSINGULUC_parallel.tsv` (`2,123` cặp)
- **Phương pháp rút mẫu:** Ngẫu nhiên phân tầng (`seed=2026`, `n=50` cặp).
- **Quy ước gắn nhãn vào cột `label` trong file `.tsv` (hoặc ngay dưới từng cặp):**
  - `OK`: Đúng nghĩa, đúng ranh giới (theo 7 tiêu chí Mục 6 `Guideline.pdf`).
  - `OMISSION`: Vế Việt bỏ sót ý quan trọng có ở vế Hán.
  - `ADDITION`: Vế Việt chứa thêm nội dung của câu khác hoặc chú thích thừa.
  - `MISSING`: Thiếu 1 vế (rỗng Hán hoặc rỗng Việt).

> **Mẹo chấm nhanh:** Bạn chỉ cần mở `bangcusi_50_pairs.tsv` (bằng Excel hoặc VS Code) để gõ nhãn `OK` / `OMISSION` / `ADDITION` vào cột `label`, sau đó chạy `python benchmark/manual_audit_sampler.py --summarize` để tự động tính bảng tỷ lệ lỗi!

---

### Mẫu 01 — Dòng TSV `19` | `bcs_d02b_duocson` | Trang `Vi:7-8|Zh:1` | Kiểu `1-2`
- **Hán:** 居士到藥山禪師，山問曰：「一乘中還著得這箇事麼？」
- **Việt:** 1. -Ông tới tham Dược Sơn. Dược Sơn hỏi: -Chuyện ấy có thể chứa trong nhất thừa không?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 02 — Dòng TSV `35` | `bcs_d03_tephong` | Trang `Vi:8-9|Zh:1-2` | Kiểu `1-1`
- **Hán:** 士乃回顧兩邊，曰：「誰恁麼道？
- **Việt:** Ông ngoảnh nhìn hai bên rồi hỏi: -Ai nói thế?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 03 — Dòng TSV `56` | `bcs_d03_tephong` | Trang `Vi:8-9|Zh:1-2` | Kiểu `1-1`
- **Hán:** 士曰：「可畏峻硬，不得問著。」
- **Việt:** -Dốc không thể nói.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 04 — Dòng TSV `76` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `1-1`
- **Hán:** 更別有？」
- **Việt:** Đơn Hà hỏi: -Chỉ là cái này hay còn gì nữa không?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 05 — Dòng TSV `80` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `2-2`
- **Hán:** 霞曰：「恁麼則瘂却天然口也。」士曰：「你瘂繇本分，累我亦瘂。」
- **Việt:** -Nếu là vậy tôi đã bị á khẩu. -Ông bị á khẩu là do bản phận sự của ông, và bây giờ ông làm tôi bị lây.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 06 — Dòng TSV `117` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `1-1`
- **Hán:** 霞曰：「昔時氣息爭忘得？」
- **Việt:** -Làm sao tôi quên được tính khí xưa?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 07 — Dòng TSV `126` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `2-2`
- **Hán:** 士以手指曰：「便與麼也還辦不出。」霞曰：「灼然是辦不出。」
- **Việt:** ông chỉ ao cho Đơn Hà và nói: -Như thế đó không thể phân biệt được. -Dĩ nhiên là không.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 08 — Dòng TSV `143` | `bcs_d05_bachlinh` | Trang `Vi:12-13|Zh:3` | Kiểu `1-1`
- **Hán:** 士曰：「師錯許人。」
- **Việt:** -Ông khen lầm rồi!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 09 — Dòng TSV `160` | `bcs_d06_tungson` | Trang `Vi:13-15|Zh:4-5` | Kiểu `1-1`
- **Hán:** 士曰：「阿兄為什麼却道得？」
- **Việt:** -Vậy vì sao ông nói?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 10 — Dòng TSV `194` | `bcs_d06_tungson` | Trang `Vi:13-15|Zh:4-5` | Kiểu `1-1`
- **Hán:** 一日，松山與居士話次，山驀拈起案上尺子云：「還見這箇麼？」
- **Việt:** 5. -Một hôm ông và Tùng Sơn đang nói chuyện, Tùng Sơn nhấc một cái thước trên bàn lên hỏi: -Ông có thấy cái này không?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 11 — Dòng TSV `201` | `bcs_d06_tungson` | Trang `Vi:13-15|Zh:4-5` | Kiểu `2-1`
- **Hán:** 山曰：「不是翁今日還道不及。」士曰：「不及箇什麼？」
- **Việt:** -Chẳng phải vậy, hôm nay chẳng phải là ông không nói được sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 12 — Dòng TSV `237` | `bcs_d10_tacxuyen` | Trang `Vi:17-18|Zh:6` | Kiểu `1-1`
- **Hán:** 川曰：「二彼同時，又爭幾許？」
- **Việt:** -Chúng ta đồng thời nên khắc biệt chẳng bao nhiêu.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 13 — Dòng TSV `251` | `bcs_d10_tacxuyen` | Trang `Vi:17-18|Zh:6` | Kiểu `1-3`
- **Hán:** 川垂下一足，士便出三兩步却回，川却收足。
- **Việt:** Tắc Xuyên thòng một chân xuống. Ông đi ra, đi được hai, ba bước quay lại nhìn. Tắc Xuyên lại kéo chân về.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 14 — Dòng TSV `272` | `bcs_d11_thachlam` | Trang `Vi:18-19|Zh:6` | Kiểu `1-1`
- **Hán:** 士曰：「便請舉來。」
- **Việt:** -Xin cứ hỏi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 15 — Dòng TSV `281` | `bcs_d11_thachlam` | Trang `Vi:18-19|Zh:6` | Kiểu `1-1`
- **Hán:** 士却回。
- **Việt:** Ông quay lại.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 16 — Dòng TSV `312` | `bcs_d13_daidongphote` | Trang `Vi:20-21|Zh:3-4` | Kiểu `2-2`
- **Hán:** 濟再舉前話，士曰：「什麼處去來？」濟又舉前話，士曰：「什麼處去來？」
- **Việt:** Phổ Tế lập lại câu hỏi, ông hỏi lại: -Ông từ đâu đến? Phổ Tế lập lại câu hỏi nữa, ông cũng hỏi lại: -Ông từ đâu đến?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 17 — Dòng TSV `324` | `bcs_d13_daidongphote` | Trang `Vi:20-21|Zh:3-4` | Kiểu `1-2`
- **Hán:** 居士一日去看普濟，濟見居士來，便掩却門曰：「多知老翁，莫與相見。」
- **Việt:** 4. -Một hôm ông đến thăm Phổ Tế. Thấy ông đến Phổ Tế đóng cửa lại nói: -Ông lão biết nhiều đừng đến thăm tôi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 18 — Dòng TSV `339` | `bcs_d14_truongtu` | Trang `Vi:21-22|Zh:4` | Kiểu `1-1`
- **Hán:** 髭少間却問士云：「適來這僧還喫棒否？」
- **Việt:** Lát sau Trương Tư hỏi ông: -Ông tăng vừa rồi có ăn gậy không?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 19 — Dòng TSV `370` | `bcs_d16b_cusi_congai` | Trang `Vi:24|Zh:7-8` | Kiểu `1-1`
- **Hán:** 元和中，居士北遊襄漢，隨處而居。
- **Việt:** Năm Nguyên Hòa (806-820) Cư sĩ Bắc du tới Nhương Hán.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 20 — Dòng TSV `391` | `bcs_d17_cu1_mato` | Trang `Vi:25-26|Zh:29` | Kiểu `2-2`
- **Hán:** 舉：「居士問馬大師：『不與萬法為侶者是什麼人？』大師云：『待汝一口吸盡西江水，却向汝道。』」
- **Việt:** Cư sĩ hỏi Mã Đại sư: -Người không cùng vạn pháp làm bạn là ai? -Đợi ông hớp một ngụm cạn hết nước sông Tây Giang tôi sẽ bảo.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 21 — Dòng TSV `441` | `bcs_ke_006` | Trang `30` | Kiểu `1-1`
- **Hán:** 處處蓮花開
- **Việt:** Khắp chốn sen nở đầy
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 22 — Dòng TSV `487` | `bcs_ke_017` | Trang `36` | Kiểu `1-1`
- **Hán:** 落第在他鄉
- **Việt:** Thi rớt tại tha hương.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 23 — Dòng TSV `527` | `bcs_ke_025` | Trang `40-41` | Kiểu `1-1`
- **Hán:** 相勸學如如
- **Việt:** Khuyên nên học như như
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 24 — Dòng TSV `603` | `bcs_ke_037` | Trang `48-49` | Kiểu `1-1`
- **Hán:** 何愁神不通
- **Việt:** Đâu buồn thần không thông.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 25 — Dòng TSV `651` | `bcs_ke_043` | Trang `54` | Kiểu `1-1`
- **Hán:** 心王應自知
- **Việt:** Tâm vương tự mình hay.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 26 — Dòng TSV `726` | `bcs_ke_053` | Trang `62-63` | Kiểu `1-1`
- **Hán:** 又度作護法
- **Việt:** Lại độ làm hộ pháp
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 27 — Dòng TSV `760` | `bcs_ke_057` | Trang `66` | Kiểu `1-1`
- **Hán:** 富者你莫貪
- **Việt:** Xin ông đừng tham phú
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 28 — Dòng TSV `834` | `bcs_ke_066` | Trang `74` | Kiểu `1-1`
- **Hán:** 病根不肯拔
- **Việt:** Tìm chẳng ra căn bệnh
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 29 — Dòng TSV `907` | `bcs_ke_075` | Trang `81-82` | Kiểu `1-1`
- **Hán:** 免得生憂悒
- **Việt:** Khỏi phải lo khổ buồn.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 30 — Dòng TSV `955` | `bcs_ke_081` | Trang `87` | Kiểu `1-1`
- **Hán:** 圓八同金七
- **Việt:** Tám viên cùng bẩy vàng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 31 — Dòng TSV `1004` | `bcs_ke_087` | Trang `92-93` | Kiểu `1-1`
- **Hán:** 五蘊若實有
- **Việt:** Năm uẩn nếu thực có
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 32 — Dòng TSV `1073` | `bcs_ke_093` | Trang `99` | Kiểu `1-1`
- **Hán:** 輪轉劫恆沙
- **Việt:** Luân hồi kiếp nào ra?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 33 — Dòng TSV `1117` | `bcs_ke_098` | Trang `104-105` | Kiểu `1-1`
- **Hán:** 心生有執滯
- **Việt:** Vô sinh chẳng thể mau
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 34 — Dòng TSV `1195` | `bcs_ke_106` | Trang `112-113` | Kiểu `1-1`
- **Hán:** 不須論地獄
- **Việt:** Chẳng tu luận địa ngục
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 35 — Dòng TSV `1258` | `bcs_ke_112` | Trang `118-119` | Kiểu `1-1`
- **Hán:** 身著無相衣
- **Việt:** Thân chẳng thấy áo mặc
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 36 — Dòng TSV `1285` | `bcs_ke_114` | Trang `120-121` | Kiểu `1-1`
- **Hán:** 是誰之過失
- **Việt:** Là lỗi ai làm mất
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 37 — Dòng TSV `1344` | `bcs_ke_119` | Trang `126-128` | Kiểu `1-1`
- **Hán:** 語汝富貴人
- **Việt:** Bảo cho người giầu có
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 38 — Dòng TSV `1387` | `bcs_ke_123` | Trang `131-132` | Kiểu `1-1`
- **Hán:** 晝夜用心功
- **Việt:** Ngày đêm dụng tâm công
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 39 — Dòng TSV `1450` | `bcs_ke_128` | Trang `137-139` | Kiểu `1-1`
- **Hán:** 色蘊自消亡
- **Việt:** Sắc uẩn tự tiêu vong
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 40 — Dòng TSV `1543` | `bcs_ke_135` | Trang `146-148` | Kiểu `1-1`
- **Hán:** 口中銜鐵片
- **Việt:** Hàm thiếc vây quanh mồm
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 41 — Dòng TSV `1565` | `bcs_ke_136` | Trang `148-149` | Kiểu `1-1`
- **Hán:** 實是不求天
- **Việt:** Chẳng cầu trời đó mà.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 42 — Dòng TSV `1605` | `bcs_ke_139` | Trang `152-154` | Kiểu `1-1`
- **Hán:** 亡想圖名利
- **Việt:** Vọng tưởng danh lợi đâu
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 43 — Dòng TSV `1665` | `bcs_ke_143` | Trang `159-161` | Kiểu `1-1`
- **Hán:** 煩惱還同住
- **Việt:** Phiền não lại ở cùng
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 44 — Dòng TSV `1729` | `bcs_ke_145` | Trang `163-166` | Kiểu `1-1`
- **Hán:** 冥道不如然
- **Việt:** Dốt đạo là dĩ nhiên
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 45 — Dòng TSV `1819` | `bcs_ke_146` | Trang `166-176` | Kiểu `1-1`
- **Hán:** 梁邊成地獄
- **Việt:** Bên kèo là địa ngục
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 46 — Dòng TSV `1892` | `bcs_ke_152` | Trang `180-181` | Kiểu `1-1`
- **Hán:** 法王呵之如稻麻
- **Việt:** Khi Pháp vương hét lúa gai à.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 47 — Dòng TSV `1931` | `bcs_ke_157` | Trang `184-185` | Kiểu `1-1`
- **Hán:** 何慮菩提道不成
- **Việt:** Sợ gì Bồ đề đạo chẳng thành.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 48 — Dòng TSV `1980` | `bcs_ke_163` | Trang `190-191` | Kiểu `1-1`
- **Hán:** 自是我無心
- **Việt:** Đều là tôi, vô tâm
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 49 — Dòng TSV `2059` | `bcs_ke_169` | Trang `198` | Kiểu `1-1`
- **Hán:** 今日還家作富兒
- **Việt:** Ngày nay là phú nhi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 50 — Dòng TSV `2099` | `bcs_ke_171` | Trang `202-204` | Kiểu `1-1`
- **Hán:** 終日閑無事
- **Việt:** Cả ngày nhàn vô sự
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 
