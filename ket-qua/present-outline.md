# Khung nội dung `present.pdf` · 5 slide

Khung này dùng để ghép bài cuối buổi. Mọi kết luận phải có số; không dùng ảnh camera, ảnh chụp CVAT, ảnh BEV hoặc dữ liệu Gold gốc.

## Slide 1 · Gói frame và chi phí sửa pre-label

**Owner:** TC  
**Nguồn:** `schedule.csv`, `r0_L3.csv`, `r1_L3_K2.csv`, lệnh `prelabel.py cost`

- Gói của TC: L3, 6 frame, <số cuboid ban đầu> cuboid pre-label.
- Bảng bốn dòng: accept, edit, delete, missed; ghi số lượng và tỷ lệ trên cùng mẫu số.
- Kết luận một câu: chi phí sửa là <số>, trong đó <loại thao tác> chiếm <số>/<tổng>.

## Slide 2 · Dây chuyền và phân vai

**Owner:** TC  
**Nguồn:** `TEAM.md`, `schedule.csv`, `schedule_r2.csv`

- Sơ đồ vòng 1 cho L3: TC (T) sang TA (K1), rồi TB (K2).
- Sơ đồ vòng 2 cho L3: TC (T) sang TB (K1), rồi TA (K2).
- Ghi owner: TA phụ trách guideline và QC5; TB phụ trách script và điều phối; TC phụ trách audit và ghép PDF.
- Kết luận một câu: mỗi người hoàn thành <số lượt> trên <số phần việc>, không có hai vai trùng trong một lượt.

## Slide 3 · Điểm yếu, hành động và kết quả vòng 2

**Owner:** TC  
**Nguồn:** `member_report_v0.md`, `member_report_v1.md`

- Bảng ba hàng TA/TB/TC: chỉ số vòng 1, mục tiêu, kết quả vòng 2 và mức đạt.
- Chỉ dùng cùng định nghĩa, đơn vị và cơ sở so sánh giữa hai vòng.
- Kết luận một câu: <số>/3 thành viên cải thiện, mức đạt mục tiêu trung bình <phần trăm>.

## Slide 4 · Hiệu quả của script

**Owner:** TB  
**Nguồn:** `script_report.md`, `script_eval_r1.json`, `script_eval_r2.json`

- Luật bắt tốt nhất và số cờ khớp audit trên tổng cờ.
- Recall và precision phải ghi tử số, mẫu số; giữ `null` và giải thích khi mẫu số bằng 0.
- So sánh vòng 1 và vòng 2 bằng cùng định nghĩa.

## Slide 5 · Quyết định QC5 và bài học Gold

**Owner:** TA  
**Nguồn:** `decision.md` hoặc `qc5.pdf`, `gold_report.md`

- Quyết định Release, Hold hoặc Rework và căn cứ định lượng.
- Hạn ngạch mẫu: <số cuboid>, <số frame quét>, <số phần việc>, <số frame khó>.
- Một bài học Gold có số; không hiển thị dữ liệu Gold gốc.

## Kiểm trước khi xuất

- Đúng 5 slide theo thứ tự trên; slide 1–3 do TC ghép, slide 4 nhận từ TB, slide 5 nhận từ TA.
- Tiêu đề tối thiểu 32 pt, nội dung tối thiểu 17 pt; mỗi slide có một kết luận chính.
- Bảng, biểu đồ và sơ đồ còn đọc được khi trình chiếu; không có chữ tràn hoặc chồng nhau.
- Mọi tỷ lệ có tử số, mẫu số và đơn vị; tổng dùng một phép tính thống nhất giữa báo cáo và slide.
- Mở lại `present.pdf`, kiểm đủ 5 trang rồi chạy `python -m labkit --checkpoint submit`.
