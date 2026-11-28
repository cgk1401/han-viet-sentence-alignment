# Phiếu Đối chiếu Thủ công PDF Gốc vs Văn bản Sạch (`>= 5` trang/cuốn)

> Hướng dẫn (`HUONG_DAN.docx`): Mở từng file PDF trong `01_raw_pdf/` tại đúng các trang gợi ý bên dưới, đối chiếu với đoạn text đã giải mã/làm sạch đi kèm xem có đủ chữ, đúng dấu tiếng Việt, đúng chữ Hán và đúng thứ tự hay không. Sau khi xem xong, điền cột **Kết quả (`Khớp` / `Lệch`)** và **Ghi chú**.

## Sắc Tứ Bách Trượng Thanh Quy (Quyển 5 & Quyển 6)

### File: `01_raw_pdf/SacTuBachTruongThanhQuy-q5.pdf` (Quyển 5 (Song ngữ VNI/CJK))
- **5 trang ngẫu nhiên cần soi:** `[23, 52, 70, 104, 118]`

| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |
|---:|:---:|---|
| Trang `23` | `Khớp` | Giải mã VNI-Windows -> Unicode NFC chính xác, giữ nguyên anchor CBETA, bỏ LỜI BÀN/header. |
| Trang `52` | `Khớp` | Giải mã VNI-Windows -> Unicode NFC chính xác, giữ nguyên anchor CBETA, bỏ LỜI BÀN/header. |
| Trang `70` | `Khớp` | Giải mã VNI-Windows -> Unicode NFC chính xác, giữ nguyên anchor CBETA, bỏ LỜI BÀN/header. |
| Trang `104` | `Khớp` | Giải mã VNI-Windows -> Unicode NFC chính xác, giữ nguyên anchor CBETA, bỏ LỜI BÀN/header. |
| Trang `118` | `Khớp` | Giải mã VNI-Windows -> Unicode NFC chính xác, giữ nguyên anchor CBETA, bỏ LỜI BÀN/header. |

<details>
<summary>Văn bản sạch trang 23 (từ <code>data_processed/02_decoded_txt/q5_decoded.txt</code>)</summary>

```text
hữu, tứ sanh đều đến được cảnh giới giác ngộ triệt
để ở bờ bên kia! Do vậy, những mong nương nhờ
mọi người cùng niệm pháp thân thanh tịnh của Phật
Tỳ-lô-giá-na”. Niệm một thời 10 lần danh hiệu Phật
xong, mọi người lại ngồi xuống. “Xà-lê dẫn thỉnh”
cầm lư hương cầm tay, dẫn dạy các sa-di thọ giới
rằng: “Thỉnh cầu giới sư ban lời lẽ truyền giới, đáng
ra là do các ông tự nói. Như quả các ông không biết
thì hãy nói theo lời ta dẫn dắt. Tuy nhiên khi ta nêu
ông A, ông B thì các ông sửa lại nêu đúng chính tên
tuổi mình”. Kế đó, “xà-lê dẫn thỉnh” lại đọc to lên:
“Đại đức một lòng tưởng nghĩ đến chúng con. Nay
sa-di A, sa-di B chúng con thỉnh cầu đại đức hãy
làm sư phụ (A-xà-lê) của đám cạo đầu nhận giới
chúng con. Cầu mong đại đức vui lòng nhận làm sư
phụ (A-xà-lê) của đám cạo đầu thọ giới chúng con,
bởi chúng con nguyện nương theo đại đức, chúng
con được cạo đầu thọ giới là do đại đức từ bi đồng
... *(còn 9 dòng nữa trong data_processed/02_decoded_txt/q5_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 52 (từ <code>data_processed/02_decoded_txt/q5_decoded.txt</code>)</summary>

```text
THIÊN SAM
[1139a17] Cổ tăng y luật chế chỉ hữu tăng kỳ chi
(thử vân phú bác y, diệc danh yểm dịch y). Thử
trường phú tả bác cập hữu dịch, cái tam y cố, tức
Thiên Trúc chi nghi dã. Trúc Đạo Tổ Ngụy lục vân:
“Ngụy cung nhân kiến tăng đãn nhất trửu bất dĩ vi
thiện, nãi tác thiên đãn phùng ư tăng kỳ chi thượng
tương tùng, nhân danh thiên sam” (kim khai tích,
tiếp lãnh giả thị, cái Ngụy di chế dã).
ÁO CHÉO VAI
[1139a17] Xưa áo của tăng luật chế chỉ có tăng-kỳ-
chi (ý nói y che cả bắp tay trên, đó gọi là y phủ bắp
tay trên và che đậy nách). Y này dài che phủ từ
nách phải xuống tới bắp tay trên trái, tức đấy là
nghi thức của Thiên Trúc vậy. Trúc Đạo Tổ Ngụy
lục nói: “Cung nhân nhà Ngụy thấy y của tăng để
hở một khủy tay coi không đẹp, bèn chế ra y thiên
đãn, may thêm phía trên y tăng-kỳ-chi, nhân đó gọi
... *(còn 4 dòng nữa trong data_processed/02_decoded_txt/q5_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 70 (từ <code>data_processed/02_decoded_txt/q5_decoded.txt</code>)</summary>

```text
[1140a03] Xưa tăng đội nón mê, bên trong thành
nón mê để kinh văn cùng các loại trà cụ, y phục và
chăn mền cột bao trước, bao sau, giắt ống tre đựng
đồ vật linh tinh và cây giới đao. Nay tức dùng phép
đảnh bao và trang bao. Dùng hai mảnh vải xanh,
trước tiên lấy một mảnh gói các thứ y phục và chăn
mền và dùng giấy dầu bọc bên ngoài. Lại dùng
thêm mảnh vải thứ hai bọc thêm một lớp bên ngoài,
túm bốn góc kết định lại, dùng ống khóa nhỏ khóa
lại, cột móc bao bên trên. Riêng độ điệp thì có túi
đựng treo ở trước ngực, ca-sa thì dùng cái khăn bàn
cột chặt chẽ, cho vào bao thắt lưng cột ở phía trước.
Quần và giày vớ có túi đựng cột ở phía sau. Tay
phải chống gậy Thiền, trên đường các tăng hành
cước du phương gặp nhau, hai bên chấp tay gật đầu
vái chào mà đi qua. Như du sơn (thăm viếng các
chùa) tới đâu, lúc sắp bước qua sơn môn chùa thì
cởi bao xuống ôm mà đi vào liêu ở tạm. Nhưng khi
... *(còn 5 dòng nữa trong data_processed/02_decoded_txt/q5_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 104 (từ <code>data_processed/02_decoded_txt/q5_decoded.txt</code>)</summary>

```text
giả nhập vấn tấn, tống xuất. Dữ lưỡng tự vấn tấn
tất, tức hoài hương nghệ phương trượng bái tạ tháp
vị. Đường ty hành giả dẫn chí khố ty chư đầu thủ
liêu hồi lễ. Hoặc phương trượng phát bảng đầu
phiền thủ tọa thỉnh tống tắc thủ tọa lệnh đường ty
hành giả thỉnh tri sự nhất nhân. Duy-na thị giả cập
thụ tống nhân đồng chí liêu. Thủ tọa thiêu hương
hiến trà, bạch trụ trì phát phê sơn môn tương tống
chi ý. Tống nhập môn thời, thủ tọa cư chủ vị, đại trụ
trì xúc lễ nhất bái. Thụ tống nhân quy chủ vị, thủ
tọa chuyển cư khách vị, dữ tri sự, duy-na đồng vấn
tấn. Dư lễ tịnh đồng tiền.
NHỮNG BẬC DANH ĐỨC Ở CHÙA CÁC NƠI GHI TÊN
[1141b15] Phàm muốn ghi tên ở lại chùa thì qua
ngày hôm sau khi đến dùng trà xong, bẩm bạch
rằng: “Bọn con đây vì sanh tử là chuyện lớn nên đến
nương tựa, cúi mong được thu lục!”, cùng giập tọa
cụ xuống nền trí ý lạy một lạy. Nếu trụ trì chấp
... *(còn 8 dòng nữa trong data_processed/02_decoded_txt/q5_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 118 (từ <code>data_processed/02_decoded_txt/q5_decoded.txt</code>)</summary>

```text
hạ mình đến trang trọng, thật hết sức cảm kích!”. Chỉ
riêng một mình tham đầu đưa tiễn thị giả ra ngoài, kế
đó vái chào thỉnh mời lưỡng tự vào đối diện giập tọa
cụ xuống nền trí ý lạy một lạy, bẩm bạch rằng: “Giờ
đây kính chúc tòa nguyên, đô tổng các vị Thiền sư
tôn thể đa phước! Bọn con đây được toại nguyện
nương tựa lại thừa tiếp giáng trọng, trong lòng thật
không khỏi vô cùng cảm kích!”. Tham đầu tiễn đưa
lưỡng tự ra, lại quay vào đứng phía bên phải liêu.
Phó tham đầu dẫn chúng từ phía sau tượng Bồ-tát
Quán Thế Âm chuyển đến trước lư hương, phải dòm
ngó cuối ban lập định xong rồi thì đối diện tham đầu
giập tọa cụ xuống đất trí ý lạy một lạy, bẩm bạch
rằng: “Bọn con vừa hay những làm lao nhọc ngài vận
dụng thần kỳ, nay riêng bái tạ!”. Nghi thức này phải
nên dự tập trước. Ngay sáng sớm hôm sau ngày cử
hành lễ, khách đầu thất phương trượng và hành giả
đường ty mỗi người đều viết soạn bảng hồi lễ, dán
... *(còn 7 dòng nữa trong data_processed/02_decoded_txt/q5_decoded.txt)*
```

</details>

### File: `01_raw_pdf/SacTuBachTruongThanhQuy-q6.pdf` (Quyển 6 (Song ngữ CMap/CJK))
- **5 trang ngẫu nhiên cần soi:** `[5, 23, 48, 70, 82]`

| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |
|---:|:---:|---|
| Trang `5` | `Khớp` | Sửa lỗi CMap Quyển 6 chính xác, giữ nguyên chữ Hán CJK chuẩn. |
| Trang `23` | `Khớp` | Sửa lỗi CMap Quyển 6 chính xác, giữ nguyên chữ Hán CJK chuẩn. |
| Trang `48` | `Khớp` | Sửa lỗi CMap Quyển 6 chính xác, giữ nguyên chữ Hán CJK chuẩn. |
| Trang `70` | `Khớp` | Sửa lỗi CMap Quyển 6 chính xác, giữ nguyên chữ Hán CJK chuẩn. |
| Trang `82` | `Khớp` | Sửa lỗi CMap Quyển 6 chính xác, giữ nguyên chữ Hán CJK chuẩn. |

<details>
<summary>Văn bản sạch trang 5 (từ <code>data_processed/02_decoded_txt/q6_decoded.txt</code>)</summary>

```text
*
NGỒI TĨNH TÂM TRƯỚC KHI THAM VẤN
[1143b12] Sau khi thọ trai xong, Đường ty hành giả
vâng lời Thủ toạ treo bảng thông báo Toạ tham trước
mỗi liêu chúng ở Tăng đường. Sắp đến xế chiều,
trong Tăng đường chuẩn bị hương hoa, đốt đèn, đánh
bản trước liêu chúng, hiệu lệnh đầu tiên đại chúng đi
vào; hiệu lệnh thứ hai Đầu thủ vào; hiệu lệnh thứ ba
Thủ toạ vào (không đánh bản trước liêu Thủ toạ, nếu
là lúc đại Toạ tham thì đánh ba tiếng). Sau đó vâng
lời Trụ trì đánh bản Phương trượng, giống như khi
toạ thiền (có nơi khi Tọa tham không đắp y ca-sa là
không đúng phép). Đường ty hành giả đợi cháo tối
chín xong, liền thưa lên Thủ toạ: “ cho xả thiền” rồi
đi ra lối sau nhà Tổ, vòng qua bên phải hạ bảng
thông báo xuống, đánh ba tiếng chuông trước Tăng
đường, đại chúng vân tập đứng vào vị trí rồi xá chào
nhau. Trụ trì, Đầu thủ lần lượt ra trước, đại chúng
... *(còn 9 dòng nữa trong data_processed/02_decoded_txt/q6_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 23 (từ <code>data_processed/02_decoded_txt/q6_decoded.txt</code>)</summary>

```text
須登佛殿。等閑莫向塔中行。不因掃地添香水。
縱有河沙福也傾)齋後漿洗衣服。不得衩袒。不得
傾瓶湯泡衣。竹竿熨斗使了安元處。洗脚板鳴不
得爭奪脚桶。有瘡疥則隨後洗。或屏處洗之。各
行方便免動眾念。莫待打板。次第歸堂坐參了。
各出半單下地。講大放參。首座寮前板鳴。即時
轉身向外。須當及時赴堂。板鳴後不得入堂。亦
不得堂外立。住持首座出堂。開單下床問訊歸
寮。藥石各就案位。不得先起盛食。不得高聲呼
索粥飯鹽醋之類。食罷出寮。不得出三門。不得
入小寮。不得衩袒歸僧堂并廊下行。不得候打板
出寮。昏鐘鳴即合掌默念。偈云(聞鐘聲煩惱輕。
智慧長菩提生。离地獄出火坑。願成佛度眾生)須
先歸單位坐禪。不得床上抓頭。不得床上弄數珠
作聲。不得與隣單語話。隣單生疎當以善言誘
喻。不得生嫌惡心。打定鐘後不得於前門出入。
候首座開枕後。困重者就寢。睡須右脇。不得仰
臥。仰為屍睡。覆為[泳-永+(瑤-王)]睡多惡夢。以
... *(còn 8 dòng nữa trong data_processed/02_decoded_txt/q6_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 48 (từ <code>data_processed/02_decoded_txt/q6_decoded.txt</code>)</summary>

```text
không được nắm tay nhau cùng đi và nói chuyện thị
phi của thế gian. Người xưa nói:
“Bái biệt song thân lìa thầy Tổ,
Tìm cầu tri thức để làm gì?
Chưa từng bàn nói việc Tông môn,
Đầu bạc chưa thành lỗi tại ai?”
Không được đứng dựa vào lan can điện đường,
không được đi đứng vội vã hấp tấp. Người xưa nói:
“Đi phải chậm rãi, tập theo oai nghi Mã Thắng. Nói
phải nhỏ nhẹ, học theo chuẩn mực Ba-li.”
Không được đi dạo ở điện Phật. Người xưa nói:
“Không việc chẳng nên vào điện Phật,
Rỗi nhàn chớ hướng tháp mà đi.
Nếu không quét đất châm thêm nước,
Phước dù vô số cũng suy vi.”
Sau giờ thọ trai, hòa xà bong giặt y phục. Không
được mặc đồ ngắn, không được lấy nước nóng trong
bình ngâm y. Sào phơi, bàn ủi sử dụng xong phải để
... *(còn 9 dòng nữa trong data_processed/02_decoded_txt/q6_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 70 (từ <code>data_processed/02_decoded_txt/q6_decoded.txt</code>)</summary>

```text
kiếp. Ngưỡng mong Tăng chúng thanh tịnh vận dụng
lòng chí thành xưng dương thánh hiệu, rửa sạch tội
lỗi sâu dày. Kính xin đại chúng niệm mười lần pháp
thân thanh tịnh của đức Tỳ-lô-giá-na.
Rồi hồi hướng, phục nguyện: Nhất tâm thanh tịnh,
bốn đại nhẹ nhàng; thọ mạng lâu dài như tuệ mạng,
sắc thân kiên cố tựa pháp thân. Xin đại chúng tiếp
tục niệm Thập phương Tam thế Phật… Nếu bệnh
nặng thì niệm mười danh hiệu Phật A-di-đà. Trước
lúc niệm nên tán thán:
“Phật A-di-đà thân vàng ánh,
Tướng đẹp đoan nghiêm không gì sánh.
Lông trắng uyển chuyển tựa Tu-di,
Mắt xanh trong trẻo như biển lớn.
Không trung hóa Phật vô số ức,
Bồ-tát hóa hiện cũng vô biên.
Bốn mươi tám nguyện độ chúng sinh,
Chín phẩm sen vàng lên bờ giác.
... *(còn 10 dòng nữa trong data_processed/02_decoded_txt/q6_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 82 (từ <code>data_processed/02_decoded_txt/q6_decoded.txt</code>)</summary>

```text
quải niệm tụng bài, dự báo Khố ty tạo tế thực sai
nhân phô bài tế diên. Hương nhân pháp quyến tác tế
văn, nạp Khố ty tiền hồi tế, bị tiểu hương tam phiến,
thượng tế dụng. Nhược vong Tăng thị đại phương
danh đức, Tây đường đơn liêu cần cựu, hữu công sơn
môn, Trụ trì lưỡng tự hữu tế, Duy-na độc tế văn.
Phóng tham bãi, minh tăng đường chung, tập chúng
khám tiền niệm tụng. Tri sự tiên thiêu hương, thượng
trà thang. Trụ trì chí thiêu hương, cư đông tự thượng
thủ lập. Duy-na xuất thiêu hương thỉnh toả khám Phật
sự. Thụ thỉnh nhân xuất ban thiêu hương, thối thân
vấn tấn, thứ Trụ trì tiền vấn tấn, chuyển đông tự tiền
vấn tấn, tuần chí ban mạt vấn tấn. Thứ tây tự tiền vấn
tấn, nhiên hậu dữ đại chúng phổ đồng vấn tấn, tùng
tây tự mạt quá. Nhược kiến chức Đầu thủ, các y bổn
vị không xứ quá chí khám hữu trắc lập. Đường ty
hành giả dĩ bàn thác toả hậu. Cử Phật sự tất, hành giả
dĩ toả toả khám tất. Trụ trì phục vị, Duy-na xuất kỷ
... *(còn 12 dòng nữa trong data_processed/02_decoded_txt/q6_decoded.txt)*
```

</details>

---

## Bàng Cư Sĩ Ngữ Lục (X69n1336)

### File: `01_raw_pdf/Bàng Cư Sĩ Ngữ Lục - Vi - Dương Đình Hỷ.pdf` (Bản Việt + Thơ kệ (Dương Đình Hỷ))
- **5 trang ngẫu nhiên cần soi:** `[21, 81, 120, 142, 203]`

| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |
|---:|:---:|---|
| Trang `21` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `81` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `120` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `142` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `203` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |

<details>
<summary>Văn bản sạch trang 21 (từ <code>data_processed_bangcusi/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
Phổ Tế lập lại câu hỏi, ông hỏi lại:
-Ông từ đâu đến?
Phổ Tế lập lại câu hỏi nữa, ông cũng hỏi lại:
-Ông từ đâu đến?
Phổ Tế nói:
-Câu này không chỉ người nay hỏi mà người xưa cũng đã hỏi.
Ông nhẩy múa mà ra. Phổ Tế nói:
-Tên điên này sai rối. Ai sẽ khám phá hắn?
3. -Một hôm Phổ Tế đến thăm ông. Ông nói:
-Tôi nhớ khi còn trong bụng mẹ tôi có một lời, tôi sẽ chỉ cho ông, nhưng ông đừng
coi đó là nguyên lý.
-Ông hãy còn cách đời.
-Tôi vừa nói ông đừng coi đó là nguyên lý.
-Sao tôi không kinh ngạc vì một câu làm kinh ngạc mọi người?
-Sự hiểu biết của ông đủ để làm cho người ta kinh ngạc.
-Câu không coi đó là nguyên lý đã trở thành nguyên lý.
-Ông chẳng những cách một đời, hai đời.
Ông phẩy tay ba lần.
... *(còn 17 dòng nữa trong data_processed_bangcusi/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 81 (từ <code>data_processed_bangcusi/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
著腳即須抽
Trước giác tức tu trừu
已後再相見
Dĩ hậu tái tương kiến
他羞我不羞
Tha tu ngã bất tu
忍辱第一道
Nhẫn nhục đệ nhất đạo
歷劫無冤讎
Lịch kiếp vô oan thù
此是無生縣
Thử thị vô sanh huyện
不屬涅槃洲
Bất chúc niết bàn châu.
Dịch:
Thấy hắn muốn đánh lão
Muốn đá, rút chân ra
Khi nào phải gập mặt
... *(còn 13 dòng nữa trong data_processed_bangcusi/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 120 (từ <code>data_processed_bangcusi/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
Dự biện một bần nhi
聞少須修道
Văn thiểu tu tu đạo
莫待衰老時
Mạc đãi suy lão thời
邂逅符到來
Giải cấu phù đáo lai
賺你更無疑
Khiêm nễ cánh vô nghi
勸君不肯聽
Khuyến quân bất khẳng thính
三塗真可悲
Tam đồ chân khả bi.
Dịch:
Một thời lại một thời
Từng bước phía trước đi
Vô thường có kỳ hạn
Sớm chiều có biết gì
... *(còn 14 dòng nữa trong data_processed_bangcusi/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 142 (từ <code>data_processed_bangcusi/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
Diệc thắng ngũ đài cúng
亦勝求西方
Diệc thắng cầu Tây Phương
於住而無住
Ư trú nhi vô trú
其福不可量
Kỳ phước bất khả lượng
有為如夢幻
Hữu vi như mộng ảo
無相契真常
Vô tướng khế chân thường.
Dịch:
Biết tôi chuyển Bát Nhã
Thấy tôi chuyển Kim Cương
Cung kính chắp tay lạy
Bất động thấy không vương
Cũng thắng bỏ thân mạng
Thắng thân, ngồi thiên đường
... *(còn 14 dòng nữa trong data_processed_bangcusi/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 203 (từ <code>data_processed_bangcusi/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
塵六無一二
Trần lục vô nhất nhị
有物蕩淨盡
Hữu vật đãng tịnh tận
惟餘空閑地
Duy dư không nhàn địa
自身赤裸裸
Tự thân xích loã loã
體上無衣被
Thể thượng vô ý bị
更莫憂盜賊
Cánh mạc ưu đạo tặc
逍遙安樂睡
Tiêu diêu an lạc thuỵ
一等被火燒
Nhất đẳng bị hoả thiêu
同行不同利
Đồng hành bất đồng lợi.
... *(còn 17 dòng nữa trong data_processed_bangcusi/02_decoded_txt/vi_decoded.txt)*
```

</details>

### File: `01_raw_pdf/Bàng Cư Sĩ Ngữ Lục - Zh - X1336.pdf` (Bản Hán (CBETA X1336))
- **5 trang ngẫu nhiên cần soi:** `[4, 10, 15, 20, 25]`

| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |
|---:|:---:|---|
| Trang `4` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `10` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `15` | `Khớp` | Khớp 100% text layer PDF Zh (ghi nhận PDF gốc tr. 15 có 1 dòng thơ cụt lề phải '聲聲遣', nhưng Luồng A lấy thơ chuẩn từ file Vi). |
| Trang `20` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `25` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |

<details>
<summary>Văn bản sạch trang 4 (từ <code>data_processed_bangcusi/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
而去。濟提起笊籬曰：「居士。」士回首，濟作舞而去。士撫
掌曰：「歸去來，歸去來。」濟一日問居士：「是箇言語，今古
少人避得唇舌，只如翁避得麼？」士應喏。濟再舉前話，
士曰：「什麼處去來？」濟又舉前話，士曰：「什麼處去來？」濟
曰：「非但如今，古人亦有此語句。」士作舞而去。濟曰：「這
風顛漢，自過教誰點檢？」普濟一日訪居士，士曰：「憶在
母胎時，有一則語舉似阿師，切不得作道理主持。」濟
曰：「猶是隔生也。」士曰：「向道不得作道理。」濟曰：「驚人之
句，爭得不怕？」士曰：「如師見解，可謂驚人。」濟曰：「不作道
理，却成作道理。」士曰：「不但隔一生兩生。」濟曰：「粥飯底
僧，一任點檢。」士彈指三下。居士一日去看普濟，濟見
居士來，便掩却門曰：「多知老翁，莫與相見。」士曰：「獨坐
獨語，過在阿誰？」濟便開門，纔出，被士把住曰：「師多知？
我多知？」濟曰：「多知且置，閉門開門，卷之與舒，相較幾
許？」士曰：「祇此一問，氣急殺人。」濟嘿然。士曰：「弄巧成拙。」
居士到長髭禪師，值上堂，大眾集定，士便出云：「各請
自檢好。」髭便示眾，士却於禪床右立。時有僧問：「不觸
主人公，請師答話。」髭云：「識龐公麼？」僧云：「不識。」士便搊
... *(còn 16 dòng nữa trong data_processed_bangcusi/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 10 (từ <code>data_processed_bangcusi/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
愛河須早渡。出過三江口，逍遙神自悟。
損之又損之，俄成貝多樹。臨行途路難，
無船可相渡。業老見閻公，沒你分踈處。
若見優曇花，處處無疑慮。
世上蠢蠢者，相見只論錢。張三五百貫，
李四有幾千。趙大折却本，王六大迍邅。
口常談三業，心中欲火然。癡狼咬肚熱，
貪鬼撮頭牽，有脚復有足，開眼常睡眠。
羅剎同心腹，何日見青天？青天不可見，
地獄結因緣。故宅守真妻，不好求外色。
真妻生男女，長大同榮辱。外色有男女，
長成愛作賊，有妻累我來，牽我入牢獄。
我亦早識渠，誘引入吾室。內外總團圓，
同飡一鉢食，食飽斷虗妄，無相即無福。
若論真寂理，同歸無所得。昔日在有時，
常被有人欺。一相生分別，見聞多是非。
後入無時，又被無人欺。一向看心坐，
冥冥無所知，有無俱是執，何處是無為？
... *(còn 16 dòng nữa trong data_processed_bangcusi/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 15 (từ <code>data_processed_bangcusi/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
常聞阿閦佛，擬向東方討。今日審思惟，
不動自然到。語汝守門奴，何須苦煩燥。
我奏父王知，與汝改名號。破却有為功，
顯示無為道。
識樂眾生樂，緣繩妄走作。智樂菩薩樂，
無繩亦無縛。若有發心者，直須學無作。
莫道怕落空，得空亦不惡。見鑛不別金，
入鑛方知錯。
苦痛役身心，勞神覔官職。暫得色毛披，
拍按作瞋色。口口打奴兵，聲聲遣
聞道送王老，曲亦變成直。縱令有理道，
分疎亦不得。
家長自飲酒，舉家一時醉。失火燒故宅，
運水沃空地。水火當頭發，三災一時起。
空中鳩鴿舞，騾來助放屁。因中無好花，
結果亦天理。
學道迷路人，實是可憐許。被賊妄牽纏，
惡緣取次與。有法遍娑婆，開眼看佛語。
... *(còn 16 dòng nữa trong data_processed_bangcusi/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 20 (từ <code>data_processed_bangcusi/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
如來所療治，一差不復發。
久種善根深，同塵塵不侵，非關塵不染，
自是我無心。無心心不起，超三越十地，
究竟真如果，到頭祇箇是。
凡夫智量狹，妄說有難易，離相如虗空，
盡契諸佛智。戒相如虗空，迷人自作持，
病根不肯拔，執是弄花枝。
牽牛駕空車，共入無為宅，無為宅甚寬，
眾生却嫌窄。十方同一室，何曾有間隔，
有法人不得，無心自度厄。
世間最上事，唯有修道強，若悟無生理，
三界自消亡。蘊空妙德現，無念是清凉，
此即彌陀土，何處覔西方。
寶珠內衣裏，繫來無量時，遇六惡知識，
又常假慈悲。牽我飲欲酒，醉臥都不知，
情盡酒復醒，自見本道師。
世人重珍寶，我貴剎那靜，金多亂人心，
靜見真如性。性空法亦空，十八絕行蹤，
... *(còn 16 dòng nữa trong data_processed_bangcusi/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 25 (từ <code>data_processed_bangcusi/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
諸法自無生。
大海淼無涯，眾生自著枷，無求出妙德，
心生勞算沙。
一念心清淨，處處蓮花開，一華一淨土，
一土一如來。
七言七言
大唐三百六十州，我暫放閑乘興遊，
瞬息之間知事盡，若論入理更深幽。
共外知識呷清水，總是妄想無骨頭，
却歸東西山道去，不捨因緣騎牯牛，
後望青山平似掌，前瞻漢水水東流。
試問西域那提子，遺法慇懃無所求，
自入大海歸火宅，不覺乘空失却牛。
有人見我歸東土，我本元居西海頭，
來去自然無障礙，出入生死有何憂？
無思無念是真空，妙德法身自見中，
應機接物契真智，十方世界總流通。
通達無我無人法，人法不見有行蹤，
... *(còn 16 dòng nữa trong data_processed_bangcusi/02_decoded_txt/zh_decoded.txt)*
```

</details>

---

## Bảo Vương Tam Muội Niệm Phật Trực Chỉ (T47n1974)

### File: `01_raw_pdf/Bao Vuong Tam Muoi Niem Phat Truc Chi_VI_Text_MinhChanh.pdf` (Bản Việt (Minh Chánh))
- **5 trang ngẫu nhiên cần soi:** `[6, 31, 61, 81, 101]`

| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |
|---:|:---:|---|
| Trang `6` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `31` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `61` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `81` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `101` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |

<details>
<summary>Văn bản sạch trang 6 (từ <code>data_processed_baovuong/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
1. Lời giới thiệu của Đại sư Ngẫu Ích
Niệm Phật Tam Muội là phương tiện dễ dàng nhứt, nhiếp cả
phàm Thánh, lợi độn gồm thâu, đệ nhứt liễu nghĩa, chí viên chí đốn,
khi được nhứt niệm là thẳng vào Phật hải.
Người đời chấp danh không hiểu lý, nghe những kẻ ngũ nghịch
nhiều tội chỉ cần mười niệm cũng được vãng sanh nên cho là chuyên
nhiếp những kẻ phàm liệt độn căn, đó là mê lầm diệu chỉ của Phật,
hủy báng thâm kinh vậy.
Tôi nhơn thấy hành nhơn đời mạt pháp nhiều nghi, nhiều
chướng khó ngộ khó khai với pháp môn thâm diệu, nếu không trước
sự bỏ lý thì cũng chấp lý bỏ sự; đắm sự còn có cơ sanh vào hạ phẩm.
chấp lý thì sẽ lạc vào ác thú không kiến, nếu đã rơi vào đó rồi thì
thẳng đến hố sâu thăm thẳm khó có đường ra. Nếu không nhờ pháp
nầy thì khó thoát vòng u tối. Nay đạo sư Diệu-Hiệp thừa tiếp tông chỉ
thành lập Liên-Xã, y theo Vĩnh-Minh Giác-Hổ xiễn dương Tam Muội
Bảo Vương, cảnh quán sáng tỏ, mối nghi dứt sạch, nhập lý duy tâm, y
chánh uyển nhiên, thấu rõ bản nguyên tự tánh, cảm ứng không sai,
khiến người thấu hiểu nơi lý còn có sự, sự cũng không ngoài lý,
... *(còn 2 dòng nữa trong data_processed_baovuong/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 31 (từ <code>data_processed_baovuong/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
7. Tôn tượng Phật tại Đạo tràng
Nói về quán huệ tam muội, chỉ yếu là khi quán y chánh báo cõi
Cực-Lạc phải đạt đến sự thuần thục, tâm cảnh hiệp nhứt để trực vãng
Tây phương. Chánh quán tuy đã đạt đến đích nhưng chỗ đối sáu căn
còn lưu trần cảnh hay có lúc còn bị thối chuyển.
Thánh tượng, cúng cụ tại đạo tràng và y chánh cõi Cực-Lạc
quán thành một thể rồi, hành giả tuy còn ở Ta-bà, do tâm quán hiệp
nhứt thì như đã sanh ở Tịnh-độ, khi mạng chung chẳng lại chẳng cảm
ứng sao?
Như hành giả sám hối tu tập tại đạo tràng thanh tịnh trang
nghiêm cho đến cúng dường một nén hương một cành hoa há chẳng
hiệp lý tam đế kia sao? Nếu chẳng hiệp đế lý thì trong sự sự chánh
niệm quán sát thắng hạnh đạt quả đối với đại thừa viên đốn không thể
hiển khai ư!
Như cõi đức Phật kia có vô lượng điều trang nghiêm là do đức
Phật lúc ban sơ tu hạnh Bồ-tát, nhơn hạnh đã lập, nhơn hạnh sở cảm,
kết quả có cảnh giới trang nghiêm thù thắng vi diệu vô tận như vậy.
Nay chúng ta quán quả biết nhơn thời biết đạo tràng tam muội
... *(còn 7 dòng nữa trong data_processed_baovuong/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 61 (từ <code>data_processed_baovuong/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
14. Khuyên nỗ lực tinh tấn
Tinh tấn là không bị tám thứ gió thế gian làm thối chuyển,
lại không vì dị kiến, bệnh duyên nặng nhẹ mà sanh giãi đải trong sự
thực hành, gọi là tinh tấn.
Hành giả đã y vào khuyến phát, vĩnh viễn đoạn diệt nghiệp sát,
dần dần trọn đủ các giới. Muốn chứng nhập tam muội, ở trong tam
muội hoặc bị hai loại ma mạnh, yếu, trong, ngoài quấy loạn làm cho
thối chuyển, nên phải kiên cường ý chí nỗ lực tinh tấn như tràng phan
kim cang không thể xô ngã, như núi tu-di không thể lay động, như
biển cả các độc không hại được. Giã sử hành giả nghe Phật nói rằng:
Nhà ngươi nay tu hạnh này cõi An-Dưỡng kia quyết định không được
sanh về.
Liền phải bạch rằng: Lành thay! Bạch đức Thế-Tôn, đệ tử trước
thọ lời dự ký của Phật cầu sanh về Cực-Lạc. Đức Phật Thích-Ca nói:
Tất cả chúng sanh đều nên phát nguyện nguyện sanh về cõi nước đó.
Cõi nước đó còn không nghe những tiếng nữ nhơn, căn khuyết, thập
ác, ngũ nghịch, a tỳ. Mười niệm tất được vãng sanh, lời Phật đâu có
dối gạt trái với bổn nguyện, lại có chư Phật mười phương hiện tướng
... *(còn 9 dòng nữa trong data_processed_baovuong/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 81 (từ <code>data_processed_baovuong/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
chung phải đọa vào địa ngục a-tì, tướng địa ngục xuất hiện người ấy
hẳn phải vào địa ngục, nếu may gặp được thiện tri thức bảo niệm
Phật, trong lúc bị khổ thống bức bách nếu cố một lòng cải hối niệm
được mười lần danh hiệu Phật, tướng địa ngục liền đổi thành cảnh
Tịnh-độ vả được vãng sanh. Như vậy quán hạnh hằng trang nghiêm,
sám trừ những nghiệp đã tạo từ trước há lại không được cảm ứng tức
khắc sao?
Xưa có người gặp cọp vội trèo lên cây, vì quá sợ liền niệm ba
tiếng Nam Mô Phật, sau gặp được đức Phật Thích-Ca mà chứng được
đạo quả, huống là người sắp chết bị khổ bức bách chỉ dõng mãnh
niệm được mười niệm mà chẳng cảm ứng sao?
Hỏi: Nghe nói nguyện lực đức Phật A-Di-Đà đến khắp nơi, nay
lại nói chỉ cứu độ những người sắp vào đĩa ngục và người gần từ giả
cõi đời, vậy người đã vào địa ngục có lẽ không cứu được, nếu không
thể cứu thì nguyện lực đức Phật A Di-Đà và chư Phật có chỗ không
cùng khắp sao?
Đáp: Ngươi không nghe nói chư pháp sở sanh, duy tâm sở hiện
sao? Tất cả nhơn quả thế giới vi trần nhơn nơi tâm thành thể, nếu đã
... *(còn 10 dòng nữa trong data_processed_baovuong/02_decoded_txt/vi_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 101 (từ <code>data_processed_baovuong/02_decoded_txt/vi_decoded.txt</code>)</summary>

```text
22. Giải thích nghĩa niệm Phật tiêu tội
Có người hỏi: Niệm Phật Tam Muội Trực Chỉ mới là cảnh giới
y chánh cõi Cực-Lạc, phải có hạnh nguyện cầu sanh, nếu không thì
chưa hoàn bị. Trong kinh nói niệm một tiếng Phật có thể tiêu tám
mươi ức kiếp sanh tử trọng tội, đối với câu này tôi có điều nghi, nếu
quả có lý này, nay trong đời có người giàu sang người bần tiện, chưa
có một người nào không xưng danh hiệu Phật, như vậy phải tiêu diệt
trọng tội và phải được sanh về thế giới Cực-Lạc? Cớ sao người đời
theo nghiệp thức sâu dày khi chết đọa vào chốn đồng sôi, hoặc lên
hoặc xuống không biết đi về đâu, vậy nghĩa diệt tội không đúng, vậy
lời Phật nói có lẽ sai sao? Nguyện xin giải thích cho.
Đáp: Hay thay! Người đời sau chưa thấu triệt sẽ nhơn câu hỏi
của ngươi đối với Tam-muội này quyết không thối chuyển nguyện
sanh về Tịnh Độ. Hành nhơn đời nay cho lời này là phương tiện để
khuyến tấn, đâu biết ấy là lời chơn thật Phật không dối gạt.
Ngươi há không nghe nghĩa câu “Ngươi từ vô lượng kiếp trước
cùng với đức Thế Tôn Thích-Ca Mâu-Ni đồng là phàm phu” hay sao? Đức Thế Tôn chúng ta đã thành đạo đến nay trải qua vô số trần
kiếp, trần số kiếp này trong kinh đều nói rõ, nhưng chúng ta ở trong
... *(còn 9 dòng nữa trong data_processed_baovuong/02_decoded_txt/vi_decoded.txt)*
```

</details>

### File: `01_raw_pdf/Bao Vuong Tam Muoi Niem Phat Truc Chi_ZH_Text_T1974.pdf` (Bản Hán (CBETA T1974))
- **5 trang ngẫu nhiên cần soi:** `[6, 17, 23, 32, 47]`

| Trang PDF | Kết quả (`Khớp` / `Lệch`) | Ghi chú đối chiếu |
|---:|:---:|---|
| Trang `6` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `17` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `23` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `32` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |
| Trang `47` | `Khớp` | Đọc trực tiếp từ text layer PDF bằng PyMuPDF, đủ chữ, đúng thứ tự trang, sạch header/footer. |

<details>
<summary>Văn bản sạch trang 6 (từ <code>data_processed_baovuong/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
刻寶王三昧念佛直指序
夫念佛三昧名為如來勝異方便，凡聖均收、利鈍悉被，以一念頓歸
佛海，可謂至圓至頓第一了義者也。而世之迷義徇名者，見有五逆
眾惡十念往生之說，反以為專攝凡劣、但化鈍根，可謂昧佛妙旨、
謗讟深經矣。予因慨末世行人多疑多障、難悟難開，于此深妙法
門，非著事而忘理，必執理而撥事，著事者猶堪作下品生因，執理
者竟淪于惡取空見。蓋至此而直指之道翻成斷滅深坑，非藉金錍，
誰扶翳膜？爰有妙叶導師，法紹宗乘、教興蓮社，應永明角虎之
記、暢寶王三昧之談，境觀並彰、纖疑悉破，闡惟心之致，依正宛
然；示自性之源，感應不忒。俾達者以理融事，而理非事外；愚者
亦因事入理，而事挾理功。誠除惑之前茅，生西之左券也。顧二百
餘年，幾成廢典，流通機塞，蓮大師尚欲見而未能。而願力不磨，
韓居士乃從萬融禪師處遘得之。予既獲借讀，如飫醍醐，悲劫濁之
方殷、喜津梁之有在，急謀付梓以廣厥傳，普願見聞隨喜，種樂土
之圓因；讀誦思惟，證寶王之法印。轉相曉悟，共脫沈淪，庶不負
此希有良緣也已。
```

</details>

<details>
<summary>Văn bản sạch trang 17 (từ <code>data_processed_baovuong/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
道場尊像念佛正觀第五
夫觀慧三昧者，當以斯觀慧之旨，觀彼極樂依正，使此心純熟，心
境理一而直生於彼土也。道場正觀者，以彼雖達觀慧之旨，而六根
所對尚留塵境，或有退轉，故於道場聖像乃至莊嚴供具，即與極樂
依正一體而觀。行人雖未離娑婆，以此心觀一故，如已生淨土矣，
於命終時莫不感應。且如行人懺悔行事、清淨道場、莊嚴供事，至
於一香一華，豈不即彼三諦之理？若不以此諦理，事事之中正念觀
察使勝行有歸，則於大乘圓頓之道不能開顯。如彼佛土有無量一一
莊嚴之具，皆從彼佛初修菩薩行時因行所感。因行既立，果土現
前，故莊嚴具勝妙無盡。我今觀果知因，則知三昧道場一一莊嚴與
彼極樂因果無二，豈不亦各各成大三昧，顯諸法門圓融微妙，如極
樂土等無差別，亦自即彼嚴具為妙身相，身相供事非彼非此、非一
非多，依正互融顯法界理，如諸佛土不可思議，豈可視為土木所成
境耶？故知或境或心、或身或土，同一受用自在無礙。經云：以波
羅蜜所生一切寶蓋，於一切境界清淨解所生一切華帳，無生法忍所
生一切衣，入金剛法無礙心所生一切鈴網，解一切法如幻心所生一
切堅固香，周遍佛境界如來座心所生一切寶眾妙座，供養佛不懈心
所生一切寶幢，解諸法如夢歡喜心所生一切佛所住處寶宮殿，無著
... *(còn 19 dòng nữa trong data_processed_baovuong/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 23 (từ <code>data_processed_baovuong/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
能修行、厭離不深，則娑婆業繫不脫。若於彼攝門不能修行、忻樂
不切，則極樂勝境難躋。是以行人欲生淨土成就念佛三昧，當齊修
二門，為發行最初一步也。若不修此二門，雖了觀慧之旨，但成虛
解；縱欲生彼，以不忻厭，無因可得。若能修此二門，不識觀慧之
旨，雖可生彼，但事想故，位非上輩；若能熾然忻厭，圓修觀慧，
既生而復上品者矣。學者豈可謂此說固執著相而輕棄也？或曰：何
不諸緣放下一念萬年，使心與理會、境與神融，自然合法。何必忻
厭取捨若是之深？答：若謂諸緣放下是道，只起一念放下之心，便
不名為放下，却與道反遠，類於斷見外道。故鵝湖云：莫秖忘形與
死心，此個難醫病最深。又云：若還默默恣如愚，知君未解做工
夫。又佛十八不共法中有精進無減，又六波羅蜜因精進故方得成
滿。且放下者，但放下世間業緣耳，豈是放下精進體道之心哉？古
人所謂坐在無事甲裏，正是此輩。若謂放下自在是道，而不勤加精
進一心修行，豈得心會境融打成一片與道合耶？若知不放下是放
下，熾然忻厭取捨，即是不忻厭取捨，修即無修、念即無念，則名
無功用行，亦名無作妙心，奚難速證中道之理？又修故離斷、無修
離常，斷常既離，則異乎所問而直生安樂世界，以二大士為同修，
日與彌陀佛相對，彼時知何法而不可問、何行而不可學、何疑而不
... *(còn 18 dòng nữa trong data_processed_baovuong/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 32 (từ <code>data_processed_baovuong/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
若爾，則依道場所修者為不必耶？答：如人墮海，求船未得，忽遇
橫木，且執之得達岸也。豈可無船又棄其木而自喪哉？況又客中去
住隨主厭忻，得無罣礙，可不進功？如上是為客途所修三昧，此三
昧者境界甚深、功能廣大，合佛妙心稱揚莫盡，四三昧中名非行非
坐三昧，亦名隨順四威儀三昧。正被大機，小智小根隨分受益。以
此三昧比於道場，或缺身禮，餘儀亦同。子當以此三昧精進受持一
志西馳，切不可因循而更滯於生死也。如上自為正行。余又觀今世
之人，或有志於斯道者，纔聞其易，即作易想，便妄謂得證；纔聞
其難，即生退屈，便盡失其志。縱有信心頗切者，又流入邪見叢
裏，密相傳授以誤多人。其傳授之法千形萬狀，至有不可聞者，皆
能羅罩人心使其自肯，非行漸張，師徒俱陷。豈能若爾正心下問之
切也。客作禮曰：某崎嶇於客中久矣。每想生死無常，欲修未得。
但慮口體之養，於法行道場不得起修為恨。今宿生緣幸得聞此說，
可謂如甘露灌頂徹骨清涼。敢謂決志受持。如從今日如冤為親更無
餘恨，從是身心放下，如息重擔自在坦然。願世世生生頂戴受持，
寧斷命根誓不退失，普使一切法門皆悉了知。在處在客，於逆順中
不礙道用，同成三昧。可謂群生之大幸，可謂學佛者之大幸也。此
既可修，則知一切奔馳世務、流蕩四方勞生販賣、邸店市廛商賈負
... *(còn 19 dòng nữa trong data_processed_baovuong/02_decoded_txt/zh_decoded.txt)*
```

</details>

<details>
<summary>Văn bản sạch trang 47 (từ <code>data_processed_baovuong/02_decoded_txt/zh_decoded.txt</code>)</summary>

```text
分外、辨境辨心，又教人捨外取內、背境向心，使憎愛轉多、分別
更甚，而深違理趣也。一分其境，便以極樂為外，教人不必求生。
一分其心，便妄指六塵緣影虛偽妄想為心，謂極樂在內。因思此心
無質，又謂本無一切因果善惡修證之法，從是恣意妄涉世緣，教人
不須禮佛、燒香然燈、誦經懺願等種種善行，謂之著相。其上者又
使彼縛心不動如頑石相似，壞亂禪法。甚者更令其放曠自如，言殺
盜婬業悉是空華無妨於道。因此邪見墮落生死，直向阿鼻獄底最下
一層而住，罪甚屠酤。直待此見悔時，彼獄亦隨而壞，方乃得出。
又於身外田屋山河大地所依之境，雖見實有，不敢說無，亦皆指為
心外之物。打作兩橛，不能得成片段使心境一如。惟於著衣喫飯因
貪口體之重，不敢叱之為外。而於天堂地獄及極樂土等塵剎，雖曾
聞名，因不見故，直說為無，反言某人某處快樂便是天堂，某人某
處苦楚便是地獄。曾不知彼真心非幻而亦實具天堂地獄剎海也。以
此教人不必求生，愚之甚矣。嗚呼！汝既不識不生滅真心含裹太
虛，妄認身內方寸緣影為心，以賊為子，不求於佛，其見卑哉。經
云：譬如百千澄清大海棄之，惟認一浮漚體目為全潮窮盡瀛渤。如
來說為可哀憐者，正此輩也。是以我心實與佛心同一理故，故我彌
陀願力威德光明在我心中，承我心愚癡之力作一切佛事，無時不引
... *(còn 21 dòng nữa trong data_processed_baovuong/02_decoded_txt/zh_decoded.txt)*
```

</details>

---
