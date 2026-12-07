"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    clean_code = code.strip().upper()
    if (
        len(clean_code) != 6 or not  clean_code.startswith("PC") or not cancel_order.isascii() and clean_code.isdigit()
    ):
        raise ValueError ("MÃ đơn phải có dạng PC và 4 chữ số")

    clean_amount = amount_text.strip()
    if not (clean_amount.isascii() and clean_amount.isdigit() or int(clean_amount) <= 0):
        raise ValueError ("Số tiền phải là số nguyên dương")

    new_order = [clean_code, "MOI", int(clean_amount)]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    clean_code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == clean_code and order[1] == "MOI":
            order[1] = "HUY"
            count +=1
        if count == 0:
            raise ValueError (f"không có đơn {clean_code} đang chờ")
    return count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    write_idx = 0
    assign_count = 0

    for read_idx in range(len(orders)):
        if orders[read_idx][1] == "MOI":
            if read_idx != write_idx:
                orders[write_idx], orders[read_idx] = orders[read_idx], orders[write_idx]
                assign_count += 2
            write_idx += 1

    return write_idx, assign_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    kept_count, assign_count = compact(orders)
    removed_count = len(orders) - kept_count
    del orders[kept_count:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    total_orders = len(orders)
    if total_orders == 0:
        return 0

    write_index = 1
    for read_index in range(1, total_orders):
        current_order = orders[read_index]
        current_code = current_order[0]

        last_kept_order = orders[write_index - 1]
        last_kept_code = last_kept_order[0]

        if current_code != last_kept_code:
            orders[write_index] = current_order
            write_index = write_index + 1

    removed_count = total_orders - write_index
    del orders[write_index:total_orders]
    return removed_count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left_index = 0
    right_index = len(orders) - 1

    while left_index < right_index:
        temporary_order = orders[left_index]
        orders[left_index] = orders[right_index]
        orders[right_index] = temporary_order

        left_index = left_index + 1
        right_index = right_index - 1
