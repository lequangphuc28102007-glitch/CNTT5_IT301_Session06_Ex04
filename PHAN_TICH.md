# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | `route` (`list[str]`) | `1. <điểm 1> -> 2. <điểm 2> -> ...` | Rỗng: `Lộ trình trống.` |
| 2. Chèn điểm dừng | `pos` (`int` qua `read_pos`), `name` (`str`) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Vị trí ngoài `[1..n+1]`: `Lỗi: Vị trí phải từ 1 đến <n+1>`<br>Tên rỗng / >40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa điểm dừng | `pos` (`int` qua `read_pos`) | `Đã xóa <tên> (dịch <k> điểm).` | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Vị trí ngoài `[1..n]` hoặc rỗng: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 4.1. Đảo ngược lộ trình | Lựa chọn `"1"` (`str`) | `Đã đảo ngược (<số_lần> lần đổi chỗ).` | Rỗng / 1 điểm: `Đã đảo ngược (0 lần đổi chỗ).` |
| 4.2. Bắt đầu từ điểm thứ k | Lựa chọn `"2"` (`str`), `k` (`int` qua `read_pos`) | `Đã xoay (<số_lần> lần đổi chỗ).` | `k` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>`k` ngoài `[1..n]`: `Lỗi: Vị trí phải từ 1 đến <n>`<br>`k = 1`: giữ nguyên, `0` lần đổi chỗ |
| Menu chính / Menu phụ | Lựa chọn phím (`str`) | Thực thi thao tác; phím `"5"` in `Chúc tài xế giao hàng thuận lợi!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `route = make_route()` và chạy vòng lặp `while True` trong `main()`.
2. Gọi `show_menu()` và nhận lựa chọn từ người dùng.
3. Chọn `"1"`: in lộ trình bằng `show_route(route)`.
4. Chọn `"2"`: gọi `read_pos("Vị trí chèn: ")`, đọc `name`, gọi `insert_stop(route, pos, name)` trong `try/except ValueError`.
5. Chọn `"3"`: gọi `read_pos("Vị trí xóa: ")`, gọi `remove_stop(route, pos)` trong `try/except ValueError`.
6. Chọn `"4"`: gọi `reorder_menu(route)` để chọn `"1"` (`reverse_route`) hoặc `"2"` (`rotate_route` với `k` từ `read_pos`).
7. Chọn `"5"`: in lời chào và thoát vòng lặp.
8. Lựa chọn khác ở menu chính: in thông báo lựa chọn không hợp lệ và tiếp tục vòng lặp.

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | `n` | `n - (pos - 1)` (trung bình $\approx \frac{n}{2}$) | `0` | $O(n)$ |
| Xóa | `n - 1` | `n - pos` (trung bình $\approx \frac{n}{2}$) | `0` | $O(n)$ |

## 4. Xoay bằng ba lần đảo

Lộ trình mẫu (`n = 5`):
`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`, xoay bắt đầu từ điểm thứ `k = 3` (chỉ số `2`):

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu (`[0..1]`) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` (1 lần đổi chỗ) |
| Đảo đoạn sau (`[2..4]`) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` (1 lần đổi chỗ) |
| Đảo cả list (`[0..4]`) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` (2 lần đổi chỗ) |

**Vì sao ba lần đảo cho đúng kết quả?**
Nếu xem danh sách là $AB$ (với $A$ là $k - 1$ phần tử đầu và $B$ là $n - k + 1$ phần tử sau), đảo riêng từng phần cho $A^R B^R$; khi đảo toàn bộ $(A^R B^R)^R$ sẽ thu được $BA$, đưa phần từ vị trí thứ $k$ lên đầu mà vẫn bảo toàn thứ tự tương đối trong từng đoạn[cite: 9, 11].

**Số lần đổi chỗ, bộ nhớ phụ:**
- Tổng số lần đổi chỗ khoảng $\approx n$ (với $k = 3, n = 5$ là $1 + 1 + 2 = 4$ lần đổi chỗ), độ phức tạp thời gian $O(n)$[cite: 9, 11].
- **Bộ nhớ phụ:** $O(1)$ vì thao tác trực tiếp trên list hiện có với vài biến chỉ số, không tạo list mới hay cắt lát như cách nối lát tốn bộ nhớ phụ $O(n)$[cite: 9, 11].
