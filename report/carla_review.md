# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chạng vạng, độ sáng trung bình 95/255. Không có vệt mưa nào trong ảnh, mặt đường chỉ hơi bóng chứ không đọng nước. Xe buýt nằm ngang chắn cả hai làn và chiếm 27,0% khung hình. Người đi bộ đi ở phía trước xe buýt, gần ống kính hơn xe, nên không bị che chút nào. So với S-01 thì đúng phần xe buýt chắn ngang, sai phần mưa, và thiếu xe con phía trước: cả 11 dòng nhãn lớp car đều không có box.
- Nhận xét nhãn: Hai box đều trùng khít hộp bao của mask nên sát vật. Bus id1 visibility 0,986 và person id3 1,0; không có vật nào dưới 20x20 px hay bị che nặng cần cân nhắc lọc. Nhìn ảnh gốc cũng không thấy vật nào thuộc ba lớp bị bỏ nhãn.
- Cần cải thiện kịch bản: Cho người chính đi ra từ mép sau xe buýt thay vì đã ở sẵn phía trước, để frame này có visibility khoảng 0,2 đến 0,6 thay vì 1,0. Nâng precipitation_deposits và wetness lên khoảng 60 vì precipitation 42 ở ảnh 960x540 gần như không nhìn ra.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đường một chiều cạnh tường đá, đèn đường đang bật. Tán cây lá kim nằm đè lên nóc xe buýt mà không thấy thân cây, nhìn như cây mọc ra từ xe; đây là chỗ trông không thật rõ nhất của frame. Mặt đường có vệt phản chiếu dài nên trông ẩm. Xe buýt chiếm 34,5% khung, người đi bộ đứng cạnh cửa trước xe và không bị che. Frame có 41 dòng nhãn nhưng chỉ 2 dòng có box.
- Nhận xét nhãn: Bus visibility 0,938, phần hụt đúng là chỗ tán cây che. Mask vẫn bám theo viền xe nên box không bị phình ra. Người đi bộ 48x145 px, visibility 1,0. Không có nhãn nào phải lọc và không thấy vật nào bị bỏ sót.
- Cần cải thiện kịch bản: 29 xe con đã sinh ra mà không chiếc nào vào khung, nên giới hạn vùng spawn xe trong bán kính khoảng 60 m quanh ego thay vì rải khắp Town03. Dời tán cây ra khỏi trục ống kính hoặc đổi chỗ đỗ xe buýt để không còn hình cây lồng vào thân xe.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng có cột đèn tín hiệu và đèn đường, trời chạng vạng, sương nhẹ làm dãy nhà phía xa mờ đi. Không thấy mưa. Xe buýt chắn ngang chiếm 26,3%, người đi bộ đi phía trước xe và nhỏ hơn các frame khác, chỉ 40x120 px. Nhà ở nền sau dựng ở mức chi tiết thấp, cạnh cửa sổ bị răng cưa.
- Nhận xét nhãn: Hai box sát vật, visibility 0,987 và 0,999. Cả 5 dòng lớp car đều không có box nên không có gì để lọc. Đèn tín hiệu và cột đèn không thuộc ba lớp nên việc chúng không có nhãn là đúng.
- Cần cải thiện kịch bản: Đang ở ngã tư mà không xe nào dừng chờ đèn, nên thêm 2 đến 3 xe đứng ở vạch dừng cho giống đường thật. Nếu muốn giữ ca hiếm thì cho người băng qua đúng lúc đèn đang xanh cho xe.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đại lộ ban đêm, đèn đường sáng dọc tường bên phải, độ sáng trung bình 71,6. Một thân cây to chắn mép trái khung hình. Có xe con màu đỏ sẫm chạy ở làn đối diện bên phải. Người đi bộ đứng sát đuôi xe buýt, vẫn ở phía trước xe. Mặt đường khô, không thấy mưa.
- Nhận xét nhãn: Ba box đều sát vật. Car id16 kích thước 129x39 px với visibility 1,0, đủ lớn để giữ. Bus visibility 0,926, phần hụt là chỗ thân cây che mép trái. Thân cây không che vật có nhãn nào nên không sinh ra box rỗng.
- Cần cải thiện kịch bản: Đây là một trong số ít frame thật sự thấy xe con, nên buộc một xe đi cùng chiều cách ego 15 đến 25 m trong suốt kịch bản. Giảm số người spawn từ 12 xuống 6 nhưng đặt trong bán kính 30 m, để có người thật sự vào khung thay vì 11 dòng nhãn rỗng.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt chiếm 43,5% khung hình, lớn nhất cả lô, lấp gần kín nửa trên ảnh. Bên phải là vỉa hè lát gạch với các chậu hoa trang trí. Người đi bộ đi phía trước xe buýt và nhìn thấy toàn thân. Trời chạng vạng, mặt đường khô.
- Nhận xét nhãn: Có một nhãn car id4 chỉ 77x5 px với visibility 0,012, là vệt xe lọt qua gầm xe buýt; nên lọc vì cao 5 px thì không gán nhãn hay huấn luyện được gì, tỉ lệ lấp của box chỉ 0,14 nên phần lớn diện tích box là nền. Hai nhãn còn lại sát vật và đầy đủ.
- Cần cải thiện kịch bản: Xe buýt quá gần, nên lùi về đúng 10 đến 12 m như S-01 yêu cầu để khung hình còn chỗ cho xe và người phía sau. Đặt ngưỡng lọc theo diện tích ngay trong bước xuất nhãn, ví dụ bỏ box dưới 400 px hoặc visibility dưới 0,1.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đường hai làn trước dãy nhà mái đỏ, đèn đường bên trái, độ sáng 73,1 và sương mỏng ở nền xa. Xe buýt chắn ngang chiếm 30,9%, người đi bộ đi trước cửa xe. Mặt đường khô hoàn toàn, không có dấu hiệu nào của mưa 42.
- Nhận xét nhãn: Hai nhãn sát vật, visibility 0,985 và 1,0. 8 dòng lớp car không có box nào. Không thấy vật nào bị bỏ sót nhãn.
- Cần cải thiện kịch bản: Bố cục lặp gần như y hệt phần còn lại của lô, nên đổi góc đặt camera sang 30 đến 45 độ so với thân xe buýt thay vì luôn vuông góc. Tăng precipitation_deposits để mặt đường có vũng nước, vì nhìn ảnh hiện tại không ai đoán ra trời đang mưa.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Đường trước khối nhà gạch đỏ, có đèn tín hiệu đỏ ở nền và ánh đỏ hắt xuống mặt đường; đây là một trong vài frame mặt đường trông thật sự ướt. Một xe sedan xanh đen bị cắt ở mép trái khung. Xe buýt chiếm 24,4%, người đi bộ vẫn ở phía trước xe buýt.
- Nhận xét nhãn: Car id12 bị biên ảnh cắt, box 207x71 ôm đúng phần nhìn thấy, khi đưa sang CVAT thì phải bật truncated. Car id7 chỉ 82x18 px với visibility 0,183, là dải xe lọt qua gầm xe buýt, nên lọc. Bus và person đều sát vật.
- Cần cải thiện kịch bản: Giữ ánh đèn tín hiệu phản chiếu trên mặt ướt vì đúng chất đêm mưa, và nhân rộng kiểu cảnh này ra cả lô. Cho xe sedan bên trái tiến vào giữa khung thay vì nằm ở mép, để có thêm một xe con đủ lớn làm nhãn.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh trong hầm chui, tường ốp gạch trắng và trụ bê tông bên trái, đèn hầm làm 12,0% số điểm ảnh sáng trên mức 200. Mặt đường phản chiếu mạnh, ướt rõ nhất lô. Xe buýt gần như lấp kín lòng hầm, người đi bộ đứng cạnh trụ. Ở trong hầm thì mưa và góc mặt trời -8 độ của S-01 không còn tác dụng gì lên ảnh.
- Nhận xét nhãn: Car id2 chỉ 38x9 px với visibility 0,031, là mảnh xe lọt qua gầm xe buýt, nên lọc. Bus visibility 0,986 và person 1,0, box sát vật. Đuôi xe buýt chồng vào trụ nhưng mask vẫn tách đúng hai vật.
- Cần cải thiện kịch bản: Nếu kịch bản là đêm mưa ngoài trời thì nên bỏ các đoạn hầm chui khỏi tuyến chạy, hoặc tách thành kịch bản riêng cho ca thiếu sáng nhân tạo. Nếu giữ lại thì ghi vào metadata frame nào ở trong hầm, để lúc đánh giá mô hình không trộn hai điều kiện vào một con số.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Đường trước dãy nhà xưởng tường trắng, có trụ gạch bên phải và dây điện trên cao bên trái. Độ sáng 102,7, cao hơn phần lớn lô, sương mỏng làm nền xa bạc đi. Xe buýt chiếm 32,6%, người đi bộ ở giữa thân xe và vẫn phía trước. Không có mưa, không có xe nào khác trong khung.
- Nhận xét nhãn: Hai box sát vật, visibility 0,988 và 1,0. Cả 2 dòng lớp car đều rỗng. Viền nóc xe buýt có răng cưa nhưng mask vẫn cắt theo đúng viền đó.
- Cần cải thiện kịch bản: Độ sáng 102,7 ở đây so với 30,8 ở dc597ecd là chênh hơn ba lần trong cùng một thiết lập mặt trời -8 độ, nên cố định thêm cường độ đèn hạ tầng hoặc ghi lại điều kiện chiếu sáng của từng frame. Thêm một người đứng chờ ở vỉa hè để có cặp người gần nhau trong khung.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong trong khu dân cư, hai bên là nhà thấp, hàng rào gỗ và bãi cỏ. Độ sáng 69,7, tối hơn mức trung bình của lô. Xe buýt đỗ chắn ngang ngay chỗ đường cong, chiếm 29,7%. Người đi bộ đi phía trước bánh sau xe. Cả frame chỉ có 5 dòng nhãn nên đường vắng hoàn toàn.
- Nhận xét nhãn: Hai nhãn sát vật, visibility 0,98 và 1,0. Không có box nào quá nhỏ. Bánh sau xe buýt lún nhẹ vào mặt đường nhưng mask không vì thế mà lệch.
- Cần cải thiện kịch bản: Đường cong là vị trí tốt cho ca khuất tầm nhìn, nên đặt xe buýt sau khúc cua để ego chỉ thấy xe ở cự ly gần, thay vì đặt thẳng trước mặt. Thêm 3 đến 4 xe đỗ hai bên để giống phố nhà ở thật.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường hai làn, cây lá vàng và tường gạch bên phải, đèn đường bật. Độ sáng 87,5, mặt đường khô. Xe buýt chắn ngang chiếm 25,1%, người đi bộ đi trước cửa xe và nhìn rõ toàn thân. Cả frame chỉ có 3 dòng nhãn, tức quanh đây chỉ tồn tại đúng một người, một xe con và một xe buýt.
- Nhận xét nhãn: Hai box sát vật, visibility 0,989 và 1,0. Dòng lớp car duy nhất không có box. Không có gì để lọc và không thấy vật nào bị bỏ nhãn.
- Cần cải thiện kịch bản: Mật độ thực tế ở đây quá thấp so với trần 40 xe và 20 người mà S-01 nêu, nên đặt thêm mức sàn chứ không chỉ mức trần, ví dụ ít nhất 3 xe và 2 người trong bán kính 40 m. Cho người đi bộ dừng một nhịp giữa đường để có tư thế khác ngoài dáng đi ngang.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Phố trước tòa nhà bê tông có dãy cửa cuốn, đèn đường trên cao, độ sáng 102,7. Xe buýt chiếm 39,6% khung, người đi bộ đứng chồng lên bánh trước xe khi nhìn từ ống kính. Mặt đường khô, vạch vàng rõ. Frame có 36 dòng nhãn nhưng chỉ 2 dòng có box.
- Nhận xét nhãn: Box người chồng 86% diện tích lên box xe buýt, đáng lưu ý khi huấn luyện vì mô hình dễ coi người là chi tiết của xe. Hai mask vẫn tách đúng, visibility 0,978 và 1,0. Không có box nhỏ cần lọc.
- Cần cải thiện kịch bản: 21 xe con và 14 người đã sinh ra nhưng không ai vào khung, nên spawn theo tuyến đường của ego hoặc thu nhỏ bán kính spawn. Đặt người đi bộ lệch khỏi bánh xe ở một số frame để có cả ca chồng lấn lẫn ca tách rời, hiện cả lô chỉ có ca chồng lấn.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Phố hẹp giữa tường đá bên phải và tường rào nhà bên trái, sương dày, đèn đường tạo quầng sáng, độ sáng 74,3. Xe buýt chắn ngang chiếm 22,2%, nhỏ nhất cả lô. Người đi bộ đi phía trước xe. Có một xe màu sáng ló ra sau đuôi xe buýt.
- Nhận xét nhãn: Hai nhãn lớp car đều nằm ở ranh giới phải lọc: car id17 chỉ 23x29 px với visibility 0,265, còn car id2 là dải 80x6 px với visibility 0,028. Theo ngưỡng 20x20 px của bài thì id17 vừa đủ giữ, id2 phải bỏ. Bus và person sát vật, visibility 0,989 và 1,0.
- Cần cải thiện kịch bản: Chiếc xe ló sau đuôi xe buýt đúng là ca mong muốn, nên cho nó tiến thêm 2 đến 3 m để lộ nửa thân, thành nhãn dùng được thay vì một ô 23x29. Hạ fog_density xuống khoảng 8 vì sương hiện tại làm nền xa mất gần hết chi tiết.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Phố trước tường ốp đá, có xe thể thao màu đỏ đỗ bên phải và bị cắt ở mép khung. Độ sáng 74,1, mặt đường khô. Xe buýt chắn ngang chiếm 31,2%, người đi bộ đi phía trước thân xe.
- Nhận xét nhãn: Car id14 kích thước 181x59 px với visibility 0,968, box ôm đúng phần nhìn thấy và chạm mép phải khung nên cần cờ truncated. Bus và person sát vật. Đây là một trong số ít frame có xe con đủ lớn để dùng được.
- Cần cải thiện kịch bản: Giữ kiểu bố trí có xe đỗ sát lề như frame này và áp cho cả lô, vì 19 trên 30 frame hiện không có xe con nào nhìn thấy. Cho người đi bộ bước ra từ sau chiếc xe đỏ để tạo ca bị xe đỗ che, đúng tinh thần ca hiếm mà kịch bản muốn.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đường một chiều cạnh tường đá, vạch vàng liền bên trái, đèn đường bật, độ sáng 87,8. Xe buýt chiếm 25,0%, người đi bộ đứng ở đầu xe phía bên phải. Frame này có 43 dòng nhãn, nhiều nhất lô, gồm 30 xe con và 12 người, nhưng chỉ xe buýt và một người là nhìn thấy.
- Nhận xét nhãn: Hai box sát vật, visibility 0,981 và 0,999. 41 dòng còn lại đều có bbox null. Nếu đếm số dòng mà không lọc bbox null thì frame trông như có 43 nhãn, trong khi thực dùng chỉ 2.
- Cần cải thiện kịch bản: Nên tách nhãn thành phần nhìn thấy và phần ngoài khung, hoặc thêm cờ in_view, để người dùng nhãn không hiểu nhầm mật độ. Về kịch bản, 30 xe rải khắp bản đồ mà không chiếc nào vào khung là bằng chứng rõ nhất rằng mật độ phải đặt theo vùng quanh ego.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Đường trước hàng rào cây, có ghế băng và thùng rác bên phải, độ sáng 96,1. Đây là một trong hai frame có hai người nhìn thấy: người chính đi phía trước bánh trước xe buýt, người thứ hai mặc áo xanh đứng trên vỉa hè bên phải và gần ống kính hơn nên cao 187 px.
- Nhận xét nhãn: Cả hai người đều visibility 1,0 và box sát vật. Người thứ hai dùng mẫu nhân vật cùng trang phục khác hẳn người chính, đây là frame duy nhất trong lô có hai dáng người khác nhau. Bus visibility 0,978, không có box nhỏ cần lọc.
- Cần cải thiện kịch bản: Nhân rộng đúng cách bố trí này: 28 trên 30 frame chỉ có một người nhìn thấy và luôn là cùng một mẫu nhân vật. Đặt thêm người chờ ở vỉa hè trong mọi frame và quay vòng ít nhất 5 đến 6 mẫu nhân vật khác nhau.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đường rộng trước tường gạch và hàng cây, độ sáng 88,2. Xe buýt chiếm 37,7% khung hình, người đi bộ ở phía trước đuôi xe. Frame chỉ có 3 dòng nhãn nên đường hoàn toàn vắng. Mặt đường khô, không thấy mưa.
- Nhận xét nhãn: Hai box sát vật, visibility 0,984 và 1,0. Không có gì để lọc. Không thấy vật thuộc ba lớp nào bị bỏ nhãn.
- Cần cải thiện kịch bản: Xe buýt chiếm gần 38% khung mà vẫn chỉ thấy hông xe, nên thử đặt chếch 20 đến 30 độ để lộ cả đầu xe, giúp mô hình học thêm góc nhìn. Thêm xe chạy ngược chiều để frame không trống trơn.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Đường có mũi tên rẽ sơn trên mặt đường, hàng rào gỗ trắng và cây xanh bên phải, độ sáng 96,9. Xe buýt chiếm 40,9% khung và che gần hết nền phía sau. Người đi bộ đi ngang phía trước xe, cao 163 px, lớn nhất trong các lần người chính xuất hiện.
- Nhận xét nhãn: Hai box sát vật, visibility 0,986 và 1,0. 14 dòng lớp car không có box. Mũi tên rẽ và hàng rào không thuộc ba lớp nên không cần nhãn.
- Cần cải thiện kịch bản: Xe buýt che 40,9% khung khiến phần nền gần như biến mất, nên lùi xe ra xa hoặc hạ camera xuống 1,2 m để thấy được bối cảnh. Dùng ngay chỗ mũi tên rẽ này cho một xe rẽ cắt ngang, tạo ca xe và người cùng xuất hiện.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có bốn cụm đèn tín hiệu đang đỏ, nhà gạch đỏ hai bên, độ sáng 72,7. Mặt đường phản chiếu ánh đèn đỏ nên là một trong vài frame trông có nước. Xe buýt dừng chắn ngang giữa ngã tư trong lúc đèn đỏ, chiếm 26,6%. Người đi bộ đi phía trước xe, thân hẹp 27 px vì đang đi chếch về phía ống kính.
- Nhận xét nhãn: Hai box sát vật, visibility 0,988 và 1,0. Box người chỉ 27x126 nhưng tỉ lệ lấp 0,68, cao hơn mức 0,47 đến 0,53 thường thấy, đúng với tư thế đi chếch. Không có nhãn nào cần lọc.
- Cần cải thiện kịch bản: Có đèn đỏ mà không xe nào dừng chờ, nên thêm hàng xe ở vạch dừng cho cảnh hợp lý. Đây cũng là frame nên nhân bản, vì ánh đèn phản chiếu trên mặt ướt chính là thứ mà mưa 42 lẽ ra phải tạo ra ở mọi frame.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Đường dưới gầm một công trình trên cao, trần có dải đèn, trụ bê tông lớn bên phải, độ sáng 90,9. Xe buýt chắn ngang chiếm 29,6%, người đi bộ đi trước bánh trước xe. Mặt đường khô và loang vệt sáng từ đèn trần.
- Nhận xét nhãn: Hai box sát vật, visibility 0,986 và 1,0. 9 dòng lớp car không có box. Trụ bê tông không che vật có nhãn nào nên không sinh box phình.
- Cần cải thiện kịch bản: Lại là một frame dưới mái che: cả lô có 6 frame như vậy (40394169, a126bc19, aa16401a, b5167bd2, ba18d40f, d5f2d73a), quá nhiều cho một kịch bản ghi rõ là ngoài trời. Nên ràng buộc tuyến chạy của ego trong các đoạn lộ thiên, hoặc ghi nhãn điều kiện che phủ cho từng frame.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Đường trước một tuyến đường trên cao, có đèn tín hiệu đỏ ở nền, độ sáng 94,6. Xe buýt chiếm 35,9%. Một xe sedan xanh đen ở bên trái bị chính xe buýt che mất nửa thân sau. Người đi bộ đi phía trước đuôi xe buýt.
- Nhận xét nhãn: Car id4 visibility 0,58 và box 129x77 ôm đúng nửa đầu xe còn thấy, nên giữ vì đây là ca che khuất một phần có ích. Car id2 chỉ 6x2 px với visibility 0,001, là box vô nghĩa và phải lọc. Bus và person sát vật.
- Cần cải thiện kịch bản: Ca xe bị xe buýt che một nửa ở frame này đúng là thứ kịch bản cần, nên lặp lại có chủ đích thay vì để ngẫu nhiên. Đặt ngưỡng lọc ngay trong bước xuất nhãn để box 6x2 px không bao giờ lọt vào file.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Cảnh trong hầm chui, tường ốp gạch bên phải, đèn tuýp trên trần, 36,0% số điểm ảnh tối dưới mức 40. Đuôi xe buýt khuất sau mép tường bê tông bên trái nên chỉ còn thấy 86% thân xe. Người đi bộ đi phía trước xe và nhìn rõ toàn thân.
- Nhận xét nhãn: Bus visibility 0,862, thấp thứ ba cả lô, box vẫn ôm đúng phần nhìn thấy nên dùng được và nên giữ làm ca che khuất của lớp bus. Person visibility 1,0 và box sát. 14 dòng lớp car đều rỗng.
- Cần cải thiện kịch bản: Giữ frame này làm ca che khuất cho xe buýt, nhưng phải bổ sung các frame mà người bị che chứ không phải xe, vì cả 30 frame không có frame nào người bị che. Nếu kịch bản muốn đêm mưa ngoài trời thì các đoạn hầm nên tách sang lô riêng.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Đường dưới một kết cấu dầm trên cao, ánh sáng mạnh và ngả vàng, độ sáng 114,0 và độ bão hòa màu 28,1, cả hai đều cao nhất lô. Xe buýt chiếm 37,2%, người đi bộ đi phía trước thân xe, mặt đường khô. So với frame tối nhất là dc597ecd ở mức 30,8 thì chênh lệch độ sáng trong cùng một lô lên tới 3,7 lần.
- Nhận xét nhãn: Hai box sát vật, visibility 0,984 và 1,0. Cả frame chỉ có 3 dòng nhãn. Không có gì cần lọc.
- Cần cải thiện kịch bản: Chênh lệch 3,7 lần trong một lô được khai báo là cùng mặt trời -8 độ cho thấy ánh sáng thực tế do đèn hạ tầng quyết định chứ không phải do thông số thời tiết. Nên ghi độ sáng trung bình từng frame vào metadata và đặt trần trên cho các đoạn quá sáng.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Cảnh trong hầm để xe nhiều tầng, không phải đường phố. Một trụ bê tông lớn cắt xe buýt thành hai mảnh nhìn thấy. Người đi bộ đứng ngay cạnh trụ, tương phản so với nền chỉ 8,5 mức sáng, thấp nhất cả lô, nên gần như không nhận ra bằng mắt trong ảnh gốc.
- Nhận xét nhãn: Box xe buýt 628x274 nhưng tỉ lệ lấp chỉ 0,52, trong khi 29 frame còn lại ở mức 0,75 đến 0,81; tức gần một nửa diện tích box là trụ bê tông và nền. Đây là ca box bao trùm cả vật che, nên giữ nhưng phải kèm cờ occluded, hoặc dùng mask thay cho box. Nhãn person ghi visibility 1,0 và đúng về hình học, nhưng người gán nhãn thủ công sẽ bỏ sót vì gần như không thấy.
- Cần cải thiện kịch bản: Bỏ hầm để xe khỏi tuyến chạy vì đây không phải cảnh đường phố mà S-01 mô tả. Nếu muốn giữ ca vật bị cột cắt đôi thì dựng lại ngoài trời bằng cột đèn hoặc cột điện, để vẫn đúng bối cảnh.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Frame sát kịch bản nhất cả lô: trời tối với độ sáng 39,6, độ bão hòa màu chỉ 4,9 nên ảnh gần như đen trắng, sương dày, có vạch người đi bộ ngay trước ống kính và mặt đường ướt. Xe buýt chắn ngang sau vạch, người đi bộ đứng trên vạch. Phía sau xe buýt lộ đèn hậu đỏ của một xe con. Vùng tối có nhiễu hạt thấy rõ.
- Nhận xét nhãn: Car id6 kích thước 57x36 px với visibility 0,457, bị xe buýt che một phần, đủ lớn để giữ. Car id2 chỉ 3x3 px với visibility 0,002, là box ba điểm ảnh và phải lọc. Bus và person sát vật, visibility 0,987 và 1,0.
- Cần cải thiện kịch bản: Đây là điều kiện ánh sáng và thời tiết mà cả lô lẽ ra phải có, nên lấy thiết lập của frame này làm chuẩn cho lần chạy sau. Thêm bước khử nhiễu hoặc kéo dài thời gian phơi sáng ảo, vì nhiễu ở vùng tối sẽ làm hỏng mask của vật nhỏ.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Đường dưới gầm cầu cạn, dầm thép và trụ bê tông hai bên, mảng tường gạch đỏ bên phải, độ sáng 97,7. Xe buýt chiếm 35,2%, người đi bộ đi phía trước đuôi xe. Mặt đường khô, có vệt sáng hắt từ đèn.
- Nhận xét nhãn: Car id4 chỉ 9x4 px nhưng visibility lại là 1,0, tức xe ở rất xa chứ không hề bị che. Đây là ví dụ cho thấy lọc theo visibility thôi là không đủ, phải lọc theo cả diện tích box; theo ngưỡng 20x20 px thì box này phải bỏ. Bus và person sát vật.
- Cần cải thiện kịch bản: Thêm điều kiện lọc kép khi xuất nhãn: bỏ box dưới 400 px diện tích và bỏ box có visibility dưới 0,1, áp cho cả ba lớp. Về cảnh, nên đưa chiếc xe ở xa đó lại gần 20 đến 30 m để thành một nhãn dùng được.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Frame tối nhất cả lô: độ sáng trung bình 30,8 và 74,4% số điểm ảnh dưới mức 40. Đuôi xe buýt chìm vào bức tường tối bên trái nên chỉ còn 80% thân xe nhìn thấy. Người đi bộ đứng ngay chỗ tối đó với tương phản 22,9 mức sáng. Mặt đường ướt và phản chiếu rõ.
- Nhận xét nhãn: Bus visibility 0,797 và box ôm đúng phần còn nhìn thấy. Person visibility 1,0 nhưng trên ảnh gốc gần như chỉ còn một bóng đen; nên giữ nhãn vì hình học đúng, song phải đánh dấu là ca khó để lúc kiểm tra chéo người gán nhãn không bị trừ điểm oan. 6 dòng lớp car đều rỗng.
- Cần cải thiện kịch bản: Thêm nguồn sáng cho đoạn này, ví dụ bật đèn pha xe ego hoặc đặt một cột đèn, vì ở mức sáng 30,8 thì người đi bộ gần như không gán nhãn thủ công được. Nếu cố ý giữ ca thiếu sáng thì phải kèm thêm kênh hồng ngoại hoặc LiDAR, mà lô này không có.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố trước tòa nhà bê tông cong, dãy cửa cuốn và quầy hàng bên trái, độ sáng 96,0. Đây là frame thứ hai có hai người nhìn thấy: người chính đi phía trước bánh trước xe buýt, người thứ hai mặc áo kẻ đứng trên vỉa hè sát mép phải khung. Xe buýt chiếm 35,4%.
- Nhận xét nhãn: Person id29 cao 92 px với visibility 0,999, box kết thúc ở x bằng 944 nên chưa chạm mép ảnh và không cần cờ truncated. Người chính và xe buýt đều sát vật. 22 dòng lớp car đều không có box.
- Cần cải thiện kịch bản: Người thứ hai ở đây chỉ đứng yên trên vỉa hè, nên cho họ bước xuống lòng đường để thành ca hai người cùng băng qua. Tăng số người ở cự ly gần: 15 người đã sinh ra nhưng chỉ 2 người vào khung.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có đèn tín hiệu và cột đèn cao bên phải, dải phân cách bên trái, độ sáng 86,0 và sương nhẹ. Xe buýt chắn ngang chiếm 28,3%, người đi bộ đi phía trước thân xe. Mặt đường khô, có ánh đèn hậu đỏ hắt dưới gầm xe buýt.
- Nhận xét nhãn: Hai box sát vật, visibility 0,982 và 1,0. 8 dòng lớp car đều rỗng. Không thấy vật thuộc ba lớp nào bị bỏ nhãn.
- Cần cải thiện kịch bản: Đo bằng dHash thì ba frame gần giống nhất với frame này là 3c3a5540, 9aa52ae6 và b5167bd2, đều cách 14 trên 64 bit, nên giãn khoảng lấy mẫu hoặc đổi vị trí ego giữa các lần chạy. Cho xe buýt chạy chậm thay vì đứng yên, để có thêm ca xe buýt đang rẽ.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Phố cạnh tường đá, cột đèn bên trái, mái ngói và cây ở nền trái, độ sáng 85,8. Xe buýt chắn ngang chiếm 23,5%, người đi bộ đi phía trước bánh trước xe. Mặt đường khô.
- Nhận xét nhãn: Car id2 là dải 81x11 px với visibility 0,094, nhìn thấy qua gầm xe buýt, nên lọc vì chỉ cao 11 px. Bus và person sát vật, visibility 0,985 và 1,0. 25 dòng lớp car còn lại không có box.
- Cần cải thiện kịch bản: Dải xe lọt qua gầm xe buýt xuất hiện ở bảy frame trong lô (2b359456, 3c3a5540, 40394169, 659549ba, a3cc7d29, cac46a37 và frame này), nên thêm luật bỏ box cao dưới 20 px ngay khi xuất nhãn. Cho chiếc xe đó dừng lệch sang bên để lộ nửa thân, thành nhãn dùng được.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:

  **1. Không frame nào có người đi bộ bị che.** Người chính (instance id3) có mặt ở cả 30 frame với visibility từ 0,999 đến 1,0. Box của họ chồng trung bình 86% diện tích lên box xe buýt, nhưng chân luôn thấp hơn đáy box xe buýt, trung bình 19 px, ở cả 30 frame. Nghĩa là người luôn đứng gần ống kính hơn xe buýt chứ chưa bao giờ ở sau xe. S-01 đặt ra ca "xe buýt chắn ngang tầm nhìn, người đi bộ băng qua", còn lô ảnh thì không tạo ra ca đó lần nào.

  **2. Mật độ giao thông không vào tới khung hình.** 533 dòng nhãn trên 30 frame mà chỉ 76 dòng có box: 30 bus, 32 person, 14 car. 457 dòng còn lại có bbox null, gồm 308 trên 322 dòng lớp car và 149 trên 181 dòng lớp person. 19 trên 30 frame không có xe con nào nhìn thấy, và trong 14 box xe con thì 8 box có cạnh ngắn dưới 20 px.

  **3. Mưa 42 không hiện lên trong ảnh, còn ánh sáng thì không nhất quán.** Không frame nào có vệt mưa hay giọt nước trên ống kính; chỉ 40394169, 3c3a5540, 9aa52ae6, cac46a37 và dc597ecd có mặt đường phản chiếu đủ để đoán là ướt. Cùng lúc đó độ sáng trung bình chạy từ 30,8 (dc597ecd) tới 114,0 (b5167bd2), chênh 3,7 lần, trong khi kịch bản khai báo một góc mặt trời duy nhất là -8 độ.

- Tình huống còn thiếu:
  - Người bị che một phần: không frame nào có. Visibility thấp nhất của lớp person trong cả lô là 0,999.
  - Người đi bộ đa dạng: chỉ một mẫu nhân vật mặc cùng bộ đồ nâu ở cả 30 frame, màu đo ở vùng thân trên trung bình (64, 51, 32) và giữ nguyên thứ tự R lớn hơn G lớn hơn B ở mọi frame. Chỉ 8a6f0943 và e04b23dc có người thứ hai.
  - Trẻ em, người đi xe hai bánh, người đẩy hàng, nhóm hai ba người đi cùng nhau: không có.
  - Xe con ở cự ly dùng được: còn 6 box trên cả lô sau khi bỏ 8 box có cạnh ngắn dưới 20 px.
  - Góc nhìn khác: xe buýt luôn gần vuông góc với trục ống kính và chiếm từ 22,2% đến 43,5% khung hình. Không frame nào nhìn thẳng vào đầu hoặc đuôi xe.
  - Vạch người đi bộ: chỉ cac46a37 có.
  - Cảnh ngoài trời đúng kịch bản: 6 trên 30 frame nằm dưới mái che (40394169, a126bc19, aa16401a, b5167bd2, ba18d40f, d5f2d73a), riêng ba18d40f là hầm để xe.
  - Bối cảnh khác nhau: đo bằng dHash có 14 cặp frame cách nhau từ 10 đến 14 trên 64 bit, ví dụ 097fbf54 với 72f550e0, 1351ff43 với 5b7d2bfe, 2b359456 với 6274601d.

- Đề xuất kịch bản cho lần chạy sau:

  | Nhóm | Hiện tại | Đề xuất cho lần chạy sau |
  |---|---|---|
  | Người đi bộ | 1 mẫu nhân vật, luôn đi phía trước xe buýt, visibility 1,0 | Quay vòng 6 mẫu, có cả trẻ em; cho người xuất phát từ mép sau xe buýt để một nửa số frame có visibility từ 0,2 đến 0,7 |
  | Xe buýt | Luôn vuông góc, chiếm 22,2% đến 43,5% khung | Giữ đúng cự ly 10 đến 12 m, thêm các lượt đặt chếch 20 đến 45 độ, và thêm ca xe buýt đang rẽ |
  | Mật độ | Trần 40 xe và 20 người trên cả bản đồ, 19 trên 30 frame không thấy xe nào | Đặt thêm mức sàn theo vùng: ít nhất 3 xe và 2 người trong bán kính 40 m quanh ego |
  | Thời tiết | precipitation 42 không nhìn ra trong ảnh | Giữ precipitation 42 nhưng nâng precipitation_deposits và wetness lên khoảng 60, hạ fog_density từ 12 xuống 8 |
  | Ánh sáng | Độ sáng trung bình chênh 3,7 lần | Ghi độ sáng từng frame vào metadata, tách các đoạn dưới mái che sang lô riêng |
  | Lấy mẫu frame | 14 cặp gần trùng theo dHash | Giãn khoảng lấy mẫu, hoặc lọc trùng bằng dHash với ngưỡng 12 trước khi chốt lô |
  | Xuất nhãn | 457 dòng bbox null, 8 box có cạnh dưới 20 px | Bỏ box dưới 400 px diện tích và box có visibility dưới 0,1; tách dòng ngoài khung khỏi file nhãn chính, hoặc thêm cờ in_view |

  Thứ tự ưu tiên: sửa chỗ đứng của người đi bộ trước, vì đó là lý do tồn tại của kịch bản này; sau đó tới mật độ quanh ego; cuối cùng là thời tiết và lọc nhãn.
