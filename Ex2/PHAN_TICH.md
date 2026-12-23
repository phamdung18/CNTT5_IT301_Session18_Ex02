# Phân tích và thiết kế Price Sort CLI

## 1. Quy tắc dữ liệu

Sản phẩm gồm mã, tên và giá. Mã được chuẩn hóa thành `DMX` + 3 chữ số; giá là số nguyên trong đoạn 10--100000. Khóa so sánh là `(giá, mã)`, nên giá thấp hơn đứng trước và nếu bằng giá thì mã nhỏ hơn đứng trước.

## 2. Input/Output và bẫy

| Chức năng | Input | Output thường | Bẫy |
|---|---|---|---|
| Xem theo giá | Chọn `1`, rồi chọn thuật toán 1--3 | In danh sách bản chép và số phép so sánh | Lựa chọn phụ sai in đúng thông báo; danh sách gốc không đổi |
| Thêm sản phẩm | Mã, tên, giá | `Đã thêm DMXxxx` | Mã sai/trùng, tên trống, giá không phải số nguyên hoặc ngoài khoảng đều in `Lỗi:` và không đổi danh sách |
| Đo thời gian | Chọn `3` | Bảng `n | selection (ms) | bubble (ms) | insertion (ms)` với n=500,1000,2000 | Dữ liệu tạo trước khi bấm giờ; mỗi thuật toán nhận bản chép cùng đầu vào |
| Thoát | Chọn `4` | Kết thúc vòng lặp | Menu sai in lỗi rồi tiếp tục |

Luồng chính: tạo dữ liệu mẫu, in menu, đọc lựa chọn; với chức năng 1 chọn thuật toán và in bản chép đã xếp; với chức năng 2 kiểm tra tuần tự rồi thêm; với chức năng 3 dựng dữ liệu và đo; chức năng 4 kết thúc.

## 3. Ba thuật toán và bộ đếm

Mỗi lần chương trình thực sự so sánh hai khóa sản phẩm, biến `comparisons` tăng một. Với Insertion sort, lần so sánh làm vòng dừng cũng được tính. Bubble sort có cờ dừng sớm sau một lượt không đổi chỗ.

Mã giả chung:

```text
result = bản chép của products
comparisons = 0
chọn thuật toán:
    selection: tìm phần tử nhỏ nhất trong phần còn lại rồi đổi chỗ
    bubble: so cặp kề nhau, đổi chỗ nếu ngược; không đổi thì dừng
    insertion: lấy phần tử hiện tại, dịch phần tử lớn hơn rồi chèn vào
trả (result, comparisons)
```

## 4. Chạy tay trên 5 sản phẩm mẫu

Danh sách mẫu ban đầu theo thứ tự hạng giá là:

```text
DMX101(690), DMX102(690), DMX110(2190), DMX104(1290), DMX107(890)
```

Kết quả cuối của cả ba là:

```text
DMX101(690), DMX102(690), DMX107(890), DMX104(1290), DMX110(2190)
```

### Selection sort

- Vị trí 0: so với 4 phần tử còn lại, chọn DMX101: 4 phép.
- Vị trí 1: so với 3 phần tử còn lại, chọn DMX102: 3 phép.
- Vị trí 2: so với 2 phần tử còn lại, chọn DMX107: 2 phép.
- Vị trí 3: so với 1 phần tử còn lại, chọn DMX104: 1 phép.
- Tổng: `4 + 3 + 2 + 1 = 10`.

### Bubble sort có dừng sớm

- Lượt 1: 4 so sánh, đưa DMX110 về cuối; phần còn lại là `101,102,104,107`.
- Lượt 2: 3 so sánh, đổi DMX104 và DMX107; phần còn lại là `101,102,107,104`.
- Lượt 3: 2 so sánh, không đổi chỗ nên cờ dừng sớm được bật.
- Tổng: `4 + 3 + 2 = 9`.

Vòng Bubble sort dừng ngay sau lượt đầu tiên không đổi chỗ, nên không phát sinh phép so sánh của lượt kế tiếp.

### Insertion sort

- Chèn DMX102: 1 so sánh với DMX101, không dịch vì cùng giá và mã nhỏ hơn.
- Chèn DMX110: 1 so sánh với DMX102, dừng.
- Chèn DMX104: 2 so sánh (với DMX110 rồi DMX102), dịch DMX110.
- Chèn DMX107: 3 so sánh (với DMX110, DMX104, DMX102), dịch hai phần tử rồi chèn.
- Tổng: `1 + 1 + 2 + 3 = 7`.

Lưu ý: phép so sánh dừng vòng được tính; vì vậy kết quả đo không chỉ đếm số lần đổi chỗ.

## 5. Trường hợp 100 phần tử

Với 100 sản phẩm đã xếp, Selection luôn so `99 + 98 + ... + 1 = 4950`; Bubble và Insertion lần lượt so 99 lần nhờ dừng sớm/lần kiểm tra biên. Với 100 sản phẩm xếp ngược, cả ba đều có 4950 phép so sánh.

## 6. Đo thời gian

Đo bằng `timeit.timeit(..., number=1)` trên máy chạy bài. Dữ liệu dùng `random.Random(5)` và được dựng trước ngoài lambda đo. Mỗi thuật toán được truyền cùng danh sách gốc; `sort_products` tự tạo bản chép.

Bảng kết quả của lần chạy thực tế:

```text
Python: 3.14.6
n | selection (ms) | bubble (ms) | insertion (ms)
500 | 26.1 | 29.5 | 14.4
1000 | 119.6 | 123.9 | 65.2
2000 | 481.9 | 508.1 | 252.5
```

Trong lần đo này, từ 500 lên 1000, Selection tăng khoảng 4.6 lần, Bubble 4.2 lần, Insertion 4.5 lần; từ 1000 lên 2000, lần lượt khoảng 4.0, 4.1 và 3.9 lần. Khi n tăng gấp đôi, thuật toán bậc hai thường tăng xấp xỉ 4 lần vì số phép so sánh có dạng O(n²), nhưng thời gian thực tế có thể lệch do bộ nhớ, bộ lập lịch và tải máy. Số phép so sánh tốt hơn để so thuật toán vì nó độc lập với tốc độ CPU, hệ điều hành và thời điểm chạy; thời gian vẫn hữu ích để biết hiệu năng thực thi thực tế.

## 7. Lưu đồ

```text
Bắt đầu -> tạo sản phẩm mẫu -> in menu -> đọc lựa chọn
    | 1 -> chọn thuật toán -> xếp bản chép -> in danh sách + số đo --+
    | 2 -> đọc mã/tên/giá -> kiểm tra -> lỗi hoặc thêm thành công ----|
    | 3 -> dựng dữ liệu -> timeit ba bản chép -> in bảng ------------|
    | 4 -> kết thúc                                                   |
    +----------------------------- quay lại menu <------------------+
```
