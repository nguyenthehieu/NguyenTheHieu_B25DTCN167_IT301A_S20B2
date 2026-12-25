## 1. Dữ liệu và quy tắc

Mỗi sản phẩm là `(tên, giá)`. Tên được trim hai đầu và so sánh không phân biệt hoa thường bằng `casefold()`. Giá nhận số nguyên từ 1.000 đến 5.000.000 đồng. Bảng gốc luôn giữ thứ tự thêm; hàm sắp xếp chỉ trả một list mới.

## 2. Input/Output từng chức năng

| Chức năng | Input | Thành công | Lỗi / edge case |
|---|---|---|---|
| Xem bảng giá | list sản phẩm | In toàn bộ theo `(giá, tên)` tăng dần | List gốc không đổi; list một phần tử vẫn được sao chép |
| Thêm sản phẩm | tên, giá | Chuẩn hóa tên, thêm cuối list gốc, báo `Đã thêm <tên>` | Tên rỗng: `Tên sản phẩm không được để trống`; giá sai: `Giá phải là số nguyên từ 1000 đến 5000000`; trùng không phân biệt hoa thường: `Sản phẩm đã có: <tên>`; dữ liệu không đổi khi lỗi |
| Đổi giá | tên, giá mới | Cập nhật giá, báo `Đã đổi giá <tên>: <cũ> -> <mới>` | Tên rỗng, giá sai, hoặc không tìm thấy `Không có sản phẩm <tên>`; dữ liệu không đổi khi lỗi |
| Xem k rẻ nhất | k nguyên từ 1 đến n | Trả và in k phần tử đầu của bản sắp xếp mới | k sai hoặc ngoài miền: `Số sản phẩm phải từ 1 đến <n>` |
| Thoát | lựa chọn 5 | In số sản phẩm hiện có rồi kết thúc | — |

Giá nhập bằng chữ, số thập phân, số âm, chuỗi rỗng, nhỏ hơn 1.000 hoặc lớn hơn 5.000.000 đều bị từ chối. Menu sai báo lỗi và quay lại menu, không kết thúc chương trình.

## 3. Luồng chương trình

1. Tạo list mẫu bằng `make_items()` theo thứ tự gửi của ngành hàng.
2. Hiện menu và đọc lựa chọn.
3. Gọi hàm nghiệp vụ tương ứng. Hàm nghiệp vụ không đọc hoặc in, chỉ trả kết quả/thông báo.
4. CLI in kết quả. Khi dữ liệu không hợp lệ, in `Lỗi: <thông báo>` và tiếp tục vòng lặp.
5. Khi chọn 5, in số sản phẩm rồi thoát.

## 4. Merge sort

- **B1 — Cơ sở:** nếu `len(items) <= 1`, trả `items[:]`. Kể cả list một phần tử cũng là list mới.
- **B2 — Chia:** lấy `middle = len(items) // 2`.
- **B3 — Tạo hai nửa:** `items[:middle]` và `items[middle:]`.
- **B4 — Xếp hai nửa:** gọi đệ quy `merge_sort_items` cho mỗi nửa.
- **B5 — Trộn:** so khóa `(giá, tên.casefold())`; thêm khóa nhỏ hơn vào list kết quả. Khi khóa bằng nhau, lấy bên trái trước. Nối phần đuôi còn lại.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu: items]) --> B{len(items) <= 1?}
    B -- Có --> C[Trả items[:] bản sao]
    B -- Không --> D[middle = len(items) // 2]
    D --> E[Gọi đệ quy sort nửa trái]
    E --> F[Gọi đệ quy sort nửa phải]
    F --> G[Trộn theo giá rồi tên]
    G --> H([Trả list mới])
    C --> H
```

### Cây chia và các lần trộn trên sáu sản phẩm mẫu

Đầu vào theo thứ tự ngành hàng: `[Dầu ăn(52000), Gạo(165000), Bánh quy(39000), Mì gói(105000), Sữa tươi(32000), Nước mắm(39000)]`.

```text
[Dầu ăn, Gạo, Bánh quy, Mì gói, Sữa tươi, Nước mắm]
├── [Dầu ăn, Gạo, Bánh quy]
│   ├── [Dầu ăn, Gạo]
│   │   ├── [Dầu ăn]
│   │   └── [Gạo]
│   └── [Bánh quy]
└── [Mì gói, Sữa tươi, Nước mắm]
    ├── [Mì gói, Sữa tươi]
    │   ├── [Mì gói]
    │   └── [Sữa tươi]
    └── [Nước mắm]
```

1. `[Dầu ăn(52000)] + [Gạo(165000)]` → `[Dầu ăn, Gạo]`.
2. `[Dầu ăn, Gạo] + [Bánh quy(39000)]` → `[Bánh quy, Dầu ăn, Gạo]`.
3. `[Mì gói(105000)] + [Sữa tươi(32000)]` → `[Sữa tươi, Mì gói]`.
4. `[Sữa tươi, Mì gói] + [Nước mắm(39000)]` → `[Sữa tươi, Nước mắm, Mì gói]`.
5. Hai nửa cuối `[Bánh quy, Dầu ăn, Gạo]` và `[Sữa tươi, Nước mắm, Mì gói]` trộn thành `[Sữa tươi(32000), Bánh quy(39000), Nước mắm(39000), Dầu ăn(52000), Mì gói(105000), Gạo(165000)]`.

Khi giá bằng nhau, tên được so sánh để thứ tự ổn định qua các lần xem. Vì vậy Bánh quy đứng trước Nước mắm 500ml ở mức 39.000 đồng.

## 5. Ba câu hỏi kiểm tra đệ quy (Session 17)

1. **Điều kiện dừng là gì?** `len(items) <= 1`; nhánh này trả list mới `items[:]`.
2. **Mỗi lần gọi bài toán nhỏ hơn thế nào?** List được chia tại `len(items) // 2`; mỗi lời gọi nhận một nửa có kích thước nhỏ hơn list hiện tại.
3. **Kết quả nhỏ ghép lại ra sao?** Hai nửa đã xếp được trộn tuyến tính theo khóa `(giá, tên)`.

Nếu điều kiện cơ sở chỉ là `len(items) == 1`, list rỗng không dừng. Chia list rỗng tạo hai list rỗng mãi, dẫn đến đệ quy vô hạn và `RecursionError`. Điều kiện `<= 1` xử lý cả rỗng lẫn một phần tử.

## 6. Độ phức tạp và quy mô lớn

Merge sort chia đôi nên có `log₂(n)` tầng; mỗi tầng trộn tổng cộng `n` phần tử. Thời gian là **O(n log n)** ở trường hợp tốt, trung bình và xấu; bộ nhớ phụ là **O(n)** cho các list con và kết quả trộn, cộng ngăn xếp đệ quy **O(log n)**.

Với 50.000 sản phẩm, merge sort thực hiện cỡ `n log₂ n` ≈ 780.000 đơn vị so sánh/ghép. Selection sort cần `n(n−1)/2` ≈ 1,25 tỷ phép so sánh. Vì vậy Merge sort phù hợp hơn nhiều cho đợt khuyến mãi lớn. Thời gian thực tế 3 giây còn phụ thuộc máy, nên không thể bảo đảm tuyệt đối chỉ bằng phân tích Big-O.
