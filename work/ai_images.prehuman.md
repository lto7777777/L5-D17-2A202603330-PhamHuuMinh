# Ảnh sinh bằng AI

- Model / công cụ: **Stable Diffusion v1.5**, repo `stable-diffusion-v1-5/stable-diffusion-v1-5`, revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`, trọng số fp16. Chạy cục bộ bằng `diffusers` 0.31.0 trên PyTorch 2.6.0+cu124, GPU NVIDIA GeForce RTX 4060 Laptop. Scheduler PNDM, 30 bước khử nhiễu, guidance scale 7,5, kích thước 640x384. Seed cố định là 1729, 1733, 1741, 1747 và 1753 nên mọi ảnh đều sinh lại được đúng như cũ. Checkpoint theo giấy phép CreativeML OpenRAIL-M, xem `data/class_pack/LICENSES/SD15.md`. Nhãn để ở `ai_images/boxes.xml` theo định dạng CVAT for images 1.1, mở lại được bằng trình gán nhãn của bài: `python scripts/label_ai.py --resume ai_images/boxes.xml`. Mọi box đều được rà lại trên từng ảnh, chỗ nào nghi ngờ thì phóng to kiểm tra rồi sửa.

- Prompt (ghi các prompt đã dùng): mỗi nhóm dùng 2 biến thể prompt, mỗi biến thể chạy 5 seed, tổng 50 lượt sinh. Cả 50 lượt dùng chung một negative prompt:

  `deformed face, distorted limbs, extra limbs, extra heads, fused bodies, warped wheels, duplicate objects, floating objects, watermark, signature, text, logo, illustration, painting, cartoon, anime, 3d render, blurry, low quality`

  | Nhóm | Biến thể | Prompt |
  |---|---|---|
  | G1 | 1 | dashcam photo from inside a car, residential street in Vietnam, a city bus parked at the kerb, a child stepping out from behind the parked bus into the road, overcast daylight, documentary road safety footage, natural proportions |
  | G1 | 2 | dashcam view through a windscreen, narrow Vietnamese residential street, stationary bus at the roadside, a small child walking out from behind the rear of the bus, parked cars along the kerb, afternoon light |
  | G2 | 1 | dashcam photo at night, Hanoi city street, heavy rain, wet asphalt with bright reflections, a pedestrian crossing the road ahead, oncoming car headlights, street lamps, documentary footage |
  | G2 | 2 | dashcam view at night in the rain, Vietnamese city street, person with an umbrella crossing in front of the car, a bus and cars stopped ahead, puddles reflecting red tail lights |
  | G3 | 1 | dashcam photo, narrow Vietnamese alley in daylight, cars parked tightly along both walls, several people walking in the alley ahead, shop fronts, documentary footage |
  | G3 | 2 | dashcam view driving slowly through a narrow residential alley in Vietnam, midday sun, parked cars on the left, pedestrians walking towards the camera, washing lines overhead |
  | G4 | 1 | dashcam photo, Vietnamese road in dense morning fog, a bus and two cars ahead with rear lights on, a person standing on the roadside verge, low visibility, documentary footage |
  | G4 | 2 | dashcam view driving into low sun glare on a Vietnamese road, strong backlight, silhouette of a bus and cars ahead, a pedestrian walking along the hard shoulder |
  | G5 | 1 | dashcam photo, crowded Vietnamese city street at rush hour, buses and cars queueing ahead, many pedestrians crossing between the vehicles, late afternoon light, documentary footage |
  | G5 | 2 | dashcam view in heavy evening traffic in Ho Chi Minh City, a city bus directly ahead, cars on both sides, people walking across the road in front, street lamps turning on |

  So với prompt gợi ý trong SCENARIO.md, tôi viết dài hơn và thêm ba thứ: nói rõ đây là góc nhìn dashcam từ trong xe, nêu đúng số lượng vật cần có (một xe buýt, một đứa trẻ), và thêm negative prompt để bớt tay chân dị dạng. Năm tình huống của đề vẫn giữ nguyên.

- Số ảnh sinh ra: 50            Số ảnh giữ lại: 25 (loại 25, đúng 5 ảnh mỗi nhóm)

  | Nhóm | Sinh | Giữ | Số box | Lý do loại chính |
  |---|---:|---:|---:|---|
  | G1 | 10 | 5 | 11 | Trùng bố cục, hoặc chỉ có đường trống không có vật nào |
  | G2 | 10 | 5 | 26 | Ảnh chỉ còn vệt đèn phơi sáng dài, không ra hình xe |
  | G3 | 10 | 5 | 16 | Ngõ trống, không có người và xe trong khung |
  | G4 | 10 | 5 | 5 | Sương mù dày tới mức cả ảnh không còn vật nào |
  | G5 | 10 | 5 | 64 | Một ảnh có nửa dưới là khối thân xe nhoè dính vào nhau |

  Thống kê nhãn: **122 box trên 25 ảnh**, gồm 16 `bus`, 77 `car` và 29 `person`; 30 box bật `occluded`, 12 box bật `truncated`. Luật đã áp dụng: bỏ vật nhỏ hơn khoảng 20x20 px, không gán xe máy và xe đạp, người đang lái xe hai bánh vẫn tính là `person` nhưng box chỉ ôm phần người chứ không ôm cả xe. Hai chỗ phải sửa tay sau khi phóng to kiểm tra: `g4_03.png` có hai xe buýt đi sát nhau bị gộp thành một box nên phải tách làm hai, và `g3_03.png` có một box bắt nhầm bọc hàng màu đỏ trên yên xe máy đỗ thành người nên đã bỏ.

- Lỗi thường gặp ở ảnh AI:
  1. **Bỏ mất nhân vật chính của kịch bản.** Nặng nhất ở G1: cả 10 ảnh đều có xe buýt và đường, nhưng không ảnh nào có đứa trẻ bước ra từ sau xe, dù prompt nêu rất rõ. Đúng cái tình huống cần bù thì mô hình lại không dựng được.
  2. **Cảnh đêm biến thành vệt sáng.** Ở G2, mô hình hiểu "đêm mưa thành phố" thành ảnh phơi sáng dài: mặt đường ướt rất đẹp nhưng xe chỉ còn là vệt đèn kéo ngang, không còn đường viền để gán box. Hai ảnh kiểu này đã bị loại và thay bằng ảnh khác.
  3. **Đường trống.** G4 (sương mù và ngược sáng) có 5 trên 10 ảnh không chứa vật nào thuộc ba lớp, chỉ còn mặt đường và sương.
  4. **Bối cảnh lệch khỏi Việt Nam.** Prompt ghi Vietnam, Hanoi, Ho Chi Minh City nhưng nhiều ảnh ra kiểu phố Nam Á, dáng xe buýt và biển hiệu không giống trong nước.
  5. **Chữ luôn là chữ giả.** Mọi biển hiệu và biển số trong 50 ảnh đều là ký tự bịa, phóng to ra thì không đọc được chữ nào.
  6. **Vật dính vào nhau.** `g4_03.png` dựng hai xe buýt lồng gần như vào nhau, ranh giới giữa hai xe phải tự xác định bằng mắt khi gán nhãn.
  7. **Vật không phải người mà trông như người.** `g3_03.png` có bọc hàng đỏ trên yên xe máy đỗ, nhìn ở cỡ ảnh gốc rất giống một người đang ngồi.
  8. **Góc nhìn không phải dashcam.** Vài ảnh G5 ra góc trên cao nhìn xuống, giống ảnh chụp từ cầu vượt hơn là từ trong xe.
  9. **Méo ở vùng cận cảnh.** Ảnh G5 bị loại có nửa dưới khung là một khối thân xe nhoè vào nhau, không tách được từng xe.

- So với ảnh CARLA, ảnh AI hơn gì và kém gì:

  **Hơn:**
  - *Đa dạng bối cảnh.* 25 ảnh AI là 25 khung cảnh khác nhau. Lô CARLA là một bố cục lặp lại 30 lần: xe buýt nằm ngang chiếm từ 22,2% đến 43,5% khung hình, người đi bộ luôn ở phía trước xe.
  - *Đa dạng người.* Ảnh AI có người đi bộ, người che ô, người ngồi xe máy, người trong đám đông. Cả 30 frame CARLA chỉ có đúng một mẫu nhân vật mặc cùng bộ đồ, và chỉ 2 frame có người thứ hai.
  - *Thời tiết nhìn thấy được.* Mưa đêm ở G2 hiện rõ qua mặt đường ướt và ánh đèn phản chiếu. Lô CARLA khai báo mưa 42 mà không frame nào thấy được mưa.
  - *Mật độ thật trong khung.* 122 box trên 25 ảnh, trung bình 4,9 box mỗi ảnh. Lô CARLA chỉ có 76 box trên 30 frame, trung bình 2,5, và 19 trên 30 frame không có xe con nào nhìn thấy.
  - *Rẻ và nhanh.* 50 ảnh sinh trong khoảng 25 phút trên một GPU máy tính xách tay, không cần dựng bản đồ, không cần chạy mô phỏng.

  **Kém:**
  - *Không có nhãn sẵn.* CARLA cho sẵn box, mask instance, mask theo lớp và visibility chính xác tới từng pixel. Ảnh AI phải gán tay từ đầu và không có mask, nên bài này chỉ có box.
  - *Không điều khiển được nội dung.* Yêu cầu trẻ em sau xe buýt thì không ra trẻ em. CARLA đặt gì thì có nấy, đúng vị trí và đúng số lượng.
  - *Tham số không có nghĩa vật lý.* CARLA ghi được mưa 42, mây 66, mặt trời -8 độ, Town03, seed 1729, chạy lại là ra đúng cảnh đó. Prompt chỉ là chữ: cùng một prompt đổi seed là ra một thế giới khác hẳn, và không suy ra được khoảng cách hay góc camera.
  - *Không có chuỗi thời gian.* CARLA cho các frame liên tiếp giữ nguyên `instance_id`, dùng được cho bài toán bám vết. 25 ảnh AI rời rạc, không vật nào xuất hiện ở hai ảnh.
  - *Không biết đâu là đúng.* Với CARLA, box sai thì đối chiếu mask là biết ngay. Với ảnh AI, vật ở xa trong sương như trong `g4_02.png` thì chính người gán nhãn cũng không chắc đó là xe buýt hay xe tải, và không có gì để kiểm lại.
  - *Chi tiết bịa.* Biển số, biển hiệu và hình dáng xe đều có thể sai. Đưa thẳng vào tập huấn luyện thì mô hình học cả những thứ không tồn tại ngoài đời.

  **Kết luận ngắn:** hai nguồn bù cho nhau chứ không thay nhau. CARLA mạnh ở chỗ nhãn chính xác và lặp lại được, nên hợp để tạo ca hiếm có kiểm soát, miễn là sửa được những vấn đề đã nêu trong `report/carla_review.md`. Ảnh AI mạnh ở chỗ đa dạng bối cảnh và ra được cảnh đường phố châu Á, nên hợp để làm tập kiểm thử độ bền của mô hình, nhưng phải gán nhãn tay và phải chấp nhận bỏ đi một phần, lần này là đúng một nửa.
