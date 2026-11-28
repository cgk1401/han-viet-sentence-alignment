# Phiếu Chấm mẫu 50 Cặp — Bàng Cư Sĩ Ngữ Lục (X69n1336)

- **Nguồn thành phẩm:** `DELIVERABLES_BANGCUSI/04_dong_hang/BANGCUSINGULUC_parallel.tsv` (`2,123` cặp)
- **Phương pháp rút mẫu:** Ngẫu nhiên phân tầng (`seed=42`, `n=50` cặp).
- **Quy ước gắn nhãn vào cột `label` trong file `.tsv` (hoặc ngay dưới từng cặp):**
  - `OK`: Đúng nghĩa, đúng ranh giới (theo 7 tiêu chí Mục 6 `Guideline.pdf`).
  - `OMISSION`: Vế Việt bỏ sót ý quan trọng có ở vế Hán.
  - `ADDITION`: Vế Việt chứa thêm nội dung của câu khác hoặc chú thích thừa.
  - `MISSING`: Thiếu 1 vế (rỗng Hán hoặc rỗng Việt).

> **Mẹo chấm nhanh:** Bạn chỉ cần mở `bangcusi_50_pairs.tsv` (bằng Excel hoặc VS Code) để gõ nhãn `OK` / `OMISSION` / `ADDITION` vào cột `label`, sau đó chạy `python benchmark/manual_audit_sampler.py --summarize` để tự động tính bảng tỷ lệ lỗi!

---

### Mẫu 01 — Dòng TSV `8` | `bcs_d01_thachdau` | Trang `Vi:6|Zh:1` | Kiểu `1-1`
- **Hán:** 頭曰：「知子恁麼，方始問子。」
- **Việt:** -Vì tôi biết ông như thế nên nay tôi mới hỏi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 02 — Dòng TSV `23` | `bcs_d02b_duocson` | Trang `Vi:7-8|Zh:1` | Kiểu `1-1`
- **Hán:** 山曰：「老僧住持事繁。」
- **Việt:** -Làm phương trượng lão tăng bận lắm!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 03 — Dòng TSV `52` | `bcs_d03_tephong` | Trang `Vi:8-9|Zh:1-2` | Kiểu `2-1`
- **Hán:** 峰笑曰：「是我拙？是公巧？」
- **Việt:** Tế Phong cười lớn: -Là tôi vụng về hay ông khéo léo.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 04 — Dòng TSV `68` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `1-3`
- **Hán:** 丹霞天然禪師一日來訪居士，纔到門首，見女子靈照携一菜籃，霞問曰：「居士在否？」
- **Việt:** 1. -Một hôm Đơn Hà Thiên Nhiên đến thăm ông. Vừa tới cửa thì thấy con gái ông là Linh Chiếu đang mang một giỏ rau. Đơn Hà hỏi: -Cư sĩ có nhà không?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 05 — Dòng TSV `94` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `1-1`
- **Hán:** 便回。
- **Việt:** Than rồi trở về nhà.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 06 — Dòng TSV `110` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `1-1`
- **Hán:** 霞曰：「引得這漢到這田地。」
- **Việt:** -Tôi đã dẫn gã tới mộng.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 07 — Dòng TSV `124` | `bcs_d04_donha` | Trang `Vi:9-12|Zh:2-3` | Kiểu `1-1`
- **Hán:** 士乃哭三聲而去。
- **Việt:** Ông khóc 3 tiếng rồi đi!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 08 — Dòng TSV `150` | `bcs_d05_bachlinh` | Trang `Vi:12-13|Zh:3` | Kiểu `1-1`
- **Hán:** 靈便珍重。
- **Việt:** -Bảo trọng!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 09 — Dòng TSV `170` | `bcs_d06_tungson` | Trang `Vi:13-15|Zh:4-5` | Kiểu `1-1`
- **Hán:** 士曰：「阿師道渠未知有箇什麼？」
- **Việt:** -Cho tôi biết nó chưa biết gì?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 10 — Dòng TSV `184` | `bcs_d06_tungson` | Trang `Vi:13-15|Zh:4-5` | Kiểu `1-1`
- **Hán:** 士曰：「不落黃葉又作麼生？」
- **Việt:** -Nếu không xanh, không vàng thì sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 11 — Dòng TSV `206` | `bcs_d07_bankhe` | Trang `Vi:15-16|Zh:5` | Kiểu `1-1`
- **Hán:** 谿曰：「大老翁見人長短在。」
- **Việt:** Đó là đại lão ông xem người dài ngắn thế nào.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 12 — Dòng TSV `220` | `bcs_d07_bankhe` | Trang `Vi:15-16|Zh:5` | Kiểu `2-2`
- **Hán:** 士曰：「是什麼？是什麼？」
- **Việt:** Ông bảo: -Vì sao? Vì sao?
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 13 — Dòng TSV `243` | `bcs_d10_tacxuyen` | Trang `Vi:17-18|Zh:6` | Kiểu `1-1`
- **Hán:** 川曰：「不是老僧，洎答公話。」
- **Việt:** -Không ai ngoài tôi trả lời ông.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 14 — Dòng TSV `274` | `bcs_d11_thachlam` | Trang `Vi:18-19|Zh:6` | Kiểu `1-1`
- **Hán:** 士曰：「這箇問訊，不覺落他便宜。」
- **Việt:** -Câu hỏi này khiến rơi vào bẫy.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 15 — Dòng TSV `284` | `bcs_d11b_nguongson` | Trang `Vi:19|Zh:6` | Kiểu `1-2`
- **Hán:** 山竪起拂子，士曰：「恰是。」
- **Việt:** Ngưỡng Sơn đưa phất tử lên. -Đúng vậy!
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 16 — Dòng TSV `302` | `bcs_d13_daidongphote` | Trang `Vi:20-21|Zh:3-4` | Kiểu `1-1`
- **Hán:** 士曰：「石頭一宗，到師處冰消瓦解。」
- **Việt:** Ông bảo: -Khi Thạch Đầu tới băng tan, ngói vỡ.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 17 — Dòng TSV `331` | `bcs_d14_truongtu` | Trang `Vi:21-22|Zh:4` | Kiểu `1-3`
- **Hán:** 居士到長髭禪師，值上堂，大眾集定，士便出云：「各請自檢好。」
- **Việt:** Ông đến thăm Trương Tư nhằm lúc Tư sắp thượng đường. Đại chúng đã tụ họp đầy đủ. Ông bước ra trước nói: -Các ông hãy tự kiểm điểm cho tốt.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 18 — Dòng TSV `348` | `bcs_d14c_tanghoaduyen` | Trang `Vi:22|Zh:7` | Kiểu `1-1`
- **Hán:** 僧無語。
- **Việt:** Ông tăng không nói được.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 19 — Dòng TSV `364` | `bcs_d15b_ke3bai` | Trang `Vi:23|Zh:7` | Kiểu `3-1`
- **Hán:** 士有偈曰：「心如境亦如，無實亦無虗。有亦不管，無亦不拘。不是賢聖，了事凡夫。
- **Việt:** 1. Tâm như cảnh cũng như Không thực cũng không hư Không quản vô vì hữu Cũng không chấp không là Không phàm phu thì thánh.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 20 — Dòng TSV `393` | `bcs_d17_cu2_nguongson` | Trang `Vi:27|Zh:29` | Kiểu `1-2`
- **Hán:** 仰山竪起拂子，居士云：『恰是。』
- **Việt:** Ngưỡng Sơn giơ phất tử lên -Đúng đó.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 21 — Dòng TSV `410` | `bcs_s17_04` | Trang `26` | Kiểu `1-1`
- **Hán:** 咄咄咄
- **Việt:** Đốt, đốt, đốt
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 22 — Dòng TSV `496` | `bcs_ke_020` | Trang `37` | Kiểu `1-1`
- **Hán:** 有男不肯婚
- **Việt:** Có trai chẳng cưới vợ
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 23 — Dòng TSV `531` | `bcs_ke_026` | Trang `41` | Kiểu `1-1`
- **Hán:** 鎔銷五岳銅
- **Việt:** Nấu chẩy năm non đồng
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 24 — Dòng TSV `621` | `bcs_ke_040` | Trang `51-52` | Kiểu `1-1`
- **Hán:** 無自亦無他
- **Việt:** Không mình không người ta
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 25 — Dòng TSV `675` | `bcs_ke_046` | Trang `56-57` | Kiểu `1-1`
- **Hán:** 運水與搬柴
- **Việt:** Xách nước, bửa củi thôi.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 26 — Dòng TSV `733` | `bcs_ke_054` | Trang `63-64` | Kiểu `1-1`
- **Hán:** 尋文轉相背
- **Việt:** Tìm văn như xoay lưng
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 27 — Dòng TSV `744` | `bcs_ke_055` | Trang `64-65` | Kiểu `1-1`
- **Hán:** 豁達無關津
- **Việt:** Người đạt không cần bến
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 28 — Dòng TSV `813` | `bcs_ke_064` | Trang `72` | Kiểu `1-1`
- **Hán:** 繫來無量時
- **Việt:** Lúc buộc vô tận thời
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 29 — Dòng TSV `908` | `bcs_ke_076` | Trang `82-83` | Kiểu `1-1`
- **Hán:** 外求非是寶
- **Việt:** Cầu ngoài chẳng của quý
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 30 — Dòng TSV `916` | `bcs_ke_077` | Trang `83-84` | Kiểu `1-1`
- **Hán:** 報汝尋真理
- **Việt:** Bảo ông tìm chân lý
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 31 — Dòng TSV `1023` | `bcs_ke_088` | Trang `93-94` | Kiểu `1-1`
- **Hán:** 圓通最大精
- **Việt:** Viên thông tối đại linh.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 32 — Dòng TSV `1049` | `bcs_ke_091` | Trang `97` | Kiểu `1-1`
- **Hán:** 多見不如盲
- **Việt:** Thấy nhiều chả bằng mù
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 33 — Dòng TSV `1112` | `bcs_ke_097` | Trang `103-104` | Kiểu `1-1`
- **Hán:** 身心如幻化
- **Việt:** Thân tâm là ảo hóa
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 34 — Dòng TSV `1161` | `bcs_ke_102` | Trang `108-109` | Kiểu `1-1`
- **Hán:** 曲亦變成直
- **Việt:** Cong biến thành thẳng rồi
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 35 — Dòng TSV `1206` | `bcs_ke_107` | Trang `113-114` | Kiểu `1-1`
- **Hán:** 非常省心力
- **Việt:** Phi thường ra công sức
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 36 — Dòng TSV `1273` | `bcs_ke_113` | Trang `119-120` | Kiểu `1-1`
- **Hán:** 賺你更無疑
- **Việt:** Khiến ông chẳng có nghi
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 37 — Dòng TSV `1353` | `bcs_ke_120` | Trang `128-129` | Kiểu `1-1`
- **Hán:** 我是世尊兒
- **Việt:** Tôi là con Thế Tôn
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 38 — Dòng TSV `1431` | `bcs_ke_126` | Trang `135-136` | Kiểu `1-1`
- **Hán:** 不如展腳睡
- **Việt:** Thẳng hai chân ngủ ngay.
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 39 — Dòng TSV `1477` | `bcs_ke_130` | Trang `140-141` | Kiểu `1-1`
- **Hán:** 無勞問姓名
- **Việt:** Không nhọc hỏi tánh danh
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 40 — Dòng TSV `1510` | `bcs_ke_133` | Trang `144-145` | Kiểu `1-1`
- **Hán:** 五歲更不長
- **Việt:** Năm tuổi chẳng khôn lớn
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 41 — Dòng TSV `1561` | `bcs_ke_136` | Trang `148-149` | Kiểu `1-1`
- **Hán:** 總是假因緣
- **Việt:** Dều là giả nhân duyên
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 42 — Dòng TSV `1646` | `bcs_ke_142` | Trang `157-159` | Kiểu `1-1`
- **Hán:** 被物牽入廛
- **Việt:** Bị vật lôi vào chợ
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 43 — Dòng TSV `1694` | `bcs_ke_144` | Trang `161-163` | Kiểu `1-1`
- **Hán:** 若論心與境
- **Việt:** Nếu luận tâm và cảnh
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 44 — Dòng TSV `1745` | `bcs_ke_146` | Trang `166-176` | Kiểu `1-1`
- **Hán:** 世上蠢蠢者
- **Việt:** Kẻ ngu xuẩn khắp nơi
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 45 — Dòng TSV `1834` | `bcs_ke_146` | Trang `166-176` | Kiểu `1-1`
- **Hán:** 分付鑰匙開
- **Việt:** Mở khóa phải có chìa
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 46 — Dòng TSV `1877` | `bcs_ke_150` | Trang `179` | Kiểu `1-1`
- **Hán:** 身隨世流心不流
- **Việt:** Thân theo người đời, tâm chẳng có
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 47 — Dòng TSV `1922` | `bcs_ke_156` | Trang `183-184` | Kiểu `1-1`
- **Hán:** 優曇時時一出現
- **Việt:** Ưu đàm thường thường khi hiện ra
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 48 — Dòng TSV `1960` | `bcs_ke_160` | Trang `188` | Kiểu `1-1`
- **Hán:** 難復難
- **Việt:** Khó càng khó
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 49 — Dòng TSV `2024` | `bcs_ke_167` | Trang `194-196` | Kiểu `1-1`
- **Hán:** 常持不離身
- **Việt:** Chẳng rời thân khi mặc
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 

### Mẫu 50 — Dòng TSV `2074` | `bcs_ke_170` | Trang `199-201` | Kiểu `1-1`
- **Hán:** 過即已過
- **Việt:** Qua rồi cho qua
- **Nhãn:** `[ OK / OMISSION / ADDITION / MISSING ]` — **Ghi chú:** 
