## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách đơn | Danh sách `orders` (`list` các đơn `[mã, trạng_thái, tiền]`) | Từng dòng `"<i>. <mã> \| <trạng thái> \| <tiền>"`, cuối cùng in `"Tổng: <n> đơn"` | Danh sách rỗng (`[]`): in `"Chưa có đơn nào."` |
| 2. Nhận đơn | `code` (`str`), `amount_text` (`str`) | Thêm `[<MÃ>, "MOI", <tiền>]` vào cuối; in `"Đã nhận đơn <MÃ>."` | Sai mã: `"Lỗi: Mã đơn phải có dạng PC và 4 chữ số"`; Sai tiền (`<= 0` hoặc không phải số nguyên): `"Lỗi: Số tiền phải là số nguyên dương"` |
| 3. Hủy đơn | `code` (`str`) | Đổi mọi đơn mã `<MÃ>` đang `"MOI"` sang `"HUY"`; in `"Đã hủy <k> đơn."` | Không có mã đó hoặc tất cả đơn mã đó đã `"HUY"`: `"Lỗi: Không có đơn <MÃ> đang chờ"` |
| 4.1. Dọn: Bỏ đơn hủy | Danh sách `orders` (`list`) | Xóa tại chỗ đơn `"HUY"`; in `"Đã bỏ <k> đơn hủy. Còn <n> đơn."` | Danh sách rỗng hoặc không có đơn `"HUY"`: `"Đã bỏ 0 đơn hủy. Còn <n> đơn."` |
| 4.2. Dọn: Gộp đơn trùng | Danh sách `orders` (`list`) | Giữ đơn đầu mỗi nhóm trùng mã liền nhau; in `"Đã gộp <k> đơn trùng. Còn <n> đơn."` | Rỗng, 1 đơn, hoặc trùng không liền nhau (`A, B, A`): `"Đã gộp 0 đơn trùng. Còn <n> đơn."` |
| 4.3. Dọn: Đảo thứ tự | Danh sách `orders` (`list`) | Đảo ngược tại chỗ bằng 2 chỉ số; in `"Đã đảo thứ tự danh sách."` | Danh sách rỗng hoặc 1 đơn: giữ nguyên không lỗi, vẫn in `"Đã đảo thứ tự danh sách."` |
| 5. Thoát & Nhập menu sai | Lựa chọn menu (`str`) | Chọn `"5"`: in `"Đã chốt danh sách đơn. Tạm biệt!"` và dừng chương trình | Menu chính nhập ngoài `1..5`: `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."`; Menu phụ nhập ngoài `1..3`: `"Lựa chọn không hợp lệ."` |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `orders = make_orders()` để nạp danh sách 9 đơn mẫu ban đầu vào bộ nhớ.
2. **Vòng lặp chính (`while True`):**
   - Hiển thị menu chính (`1` đến `5`) và đọc chuỗi lựa chọn `choice` từ bàn phím.
   - **Nếu `choice == "1"`:** Gọi `show_orders(orders)`. Nếu danh sách rỗng thì in `"Chưa có đơn nào."`; ngược lại duyệt in từng đơn kèm định dạng tiền `money()` và dòng tổng số đơn.
   - **Nếu `choice == "2"`:** Nhập `code` và `amount_text`. Mở khối `try ... except ValueError`: gọi `add_order(orders, code, amount_text)`. Nếu hợp lệ in `"Đã nhận đơn <MÃ>."`; nếu lỗi in `"Lỗi: <thông báo>"`.
   - **Nếu `choice == "3"`:** Nhập `code`. Mở khối `try ... except ValueError`: gọi `cancel_order(orders, code)`. Nếu hợp lệ in `"Đã hủy <k> đơn."`; nếu lỗi in `"Lỗi: <thông báo>"`.
   - **Nếu `choice == "4"`:** Gọi `clean_menu(orders)` hiển thị menu phụ (`1`–`3`):
     - `"1"`: Gọi `drop_cancelled(orders)` và in `"Đã bỏ <k> đơn hủy. Còn <n> đơn."`.
     - `"2"`: Gọi `merge_duplicates(orders)` và in `"Đã gộp <k> đơn trùng. Còn <n> đơn."`.
     - `"3"`: Gọi `reverse_in_place(orders)` và in `"Đã đảo thứ tự danh sách."`.
     - Khác `1..3`: In `"Lựa chọn không hợp lệ."`.
   - **Nếu `choice == "5"`:** In `"Đã chốt danh sách đơn. Tạm biệt!"` và thực hiện lệnh `break` để thoát vòng lặp, kết thúc chương trình.
   - **Trường hợp khác (`else`):** In `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` và quay lại đầu vòng lặp.

## 3. Chạy tay compact

Danh sách ban đầu (9 đơn): `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` (trong đó `PC1002` và `PC1004` có trạng thái `"HUY"`).

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 (`PC1001` - MOI) | 0 $\rightarrow$ 1 | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` (trùng vị trí, không đổi) | 0 |
| 1 (`PC1002` - HUY) | 1 | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` (bỏ qua đơn HUY) | 0 |
| 2 (`PC1003` - MOI) | 1 $\rightarrow$ 2 | `[PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` (đổi chỗ chỉ số 1 và 2) | 2 |
| 3 (`PC1003` - MOI) | 2 $\rightarrow$ 3 | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` (đổi chỗ chỉ số 2 và 3) | 4 |
| 4 (`PC1004` - HUY) | 3 | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` (bỏ qua đơn HUY) | 4 |
| 5 (`PC1005` - MOI) | 3 $\rightarrow$ 4 | `[PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006]` (đổi chỗ chỉ số 3 và 5) | 6 |
| 6 (`PC1005` - MOI) | 4 $\rightarrow$ 5 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006]` (đổi chỗ chỉ số 4 và 6) | 8 |
| 7 (`PC1005` - MOI) | 5 $\rightarrow$ 6 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006]` (đổi chỗ chỉ số 5 và 7) | 10 |
| 8 (`PC1006` - MOI) | 6 $\rightarrow$ 7 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004]` (đổi chỗ chỉ số 6 và 8) | 12 |

Kết thúc vòng lặp: hàm trả về `(7, 12)` — giữ lại **7** đơn `"MOI"` ở đầu, đẩy **2** đơn `"HUY"` (`PC1002`, `PC1004`) về cuối, với tổng cộng **12** lần gán phần tử vào danh sách.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa 1 đơn hủy ở vị trí $i$, toàn bộ $N - 1 - i$ phần tử phía sau phải dịch sang trái 1 ô. Với $K$ đơn hủy xen kẽ, tổng số lượt dịch lên tới $\approx \frac{K \cdot N}{2}$ (với $N = 200.000, K = 100.000$ là khoảng $10^{10}$ lượt dịch). | $O(N^2)$ |
| Dồn tại chỗ | Duyệt một lượt duy nhất qua $N$ phần tử, mỗi đơn `"MOI"` hoán đổi tối đa 1 lần (tối đa $2N$ phép gán). Không có bước dịch chuyển hàng loạt phần tử phía sau. | $O(N)$ |

**Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?**
- Sau khi dồn tại chỗ, toàn bộ $k$ đơn `"MOI"` đã nằm gọn ở đầu mảng (từ chỉ số `0` đến `k - 1`), còn các đơn `"HUY"` đều nằm ở phần đuôi (từ chỉ số `k` đến `N - 1`).
- Khi dùng `del orders[k:]` để cắt bỏ phần đuôi mảng, phía sau đoạn bị cắt không còn phần tử nào giữ lại nên Python không phải dịch chuyển bất kỳ phần tử nào lên trên để lấp chỗ trống, mà chỉ giải phóng tham chiếu của $N - k$ phần tử cuối trong một thao tác duy nhất ($O(N - k)$). Kết hợp với bước dồn $O(N)$, tổng độ phức tạp vẫn giữ nguyên ở mức tuyến tính $O(N)$.