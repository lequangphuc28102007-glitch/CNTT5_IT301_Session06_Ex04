"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    limit = len(route) + 1
    if pos < 1 or pos > limit:
        raise ValueError(f"Vị trí phải từ 1 đến {limit}")

    valid_name = check_name(name)
    target_idx = pos - 1

    # Nới thêm 1 phần tử tạm ở cuối rồi dịch ngược từ cuối về vị trí chèn
    route.append(None)
    shifts = 0
    for idx in range(len(route) - 1, target_idx, -1):
        route[idx] = route[idx - 1]
        shifts += 1

    route[target_idx] = valid_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    if not route or pos < 1 or pos > len(route):
        raise ValueError(f"Vị trí phải từ 1 đến {len(route)}")

    target_idx = pos - 1
    removed_stop = route[target_idx]

    # Dịch lần lượt từng phần tử phía sau sang trái để giữ đúng trật tự
    shifts = 0
    for idx in range(target_idx, len(route) - 1):
        route[idx] = route[idx + 1]
        shifts += 1

    route.pop()
    return removed_stop, shifts


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    if not route or i < 0 or j >= len(route) or i >= j:
        return 0

    left = i
    right = j
    swaps = 0

    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1

    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if not route:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    n = len(route)
    if k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if n <= 1 or k == 1:
        return 0

    # Đảo [0 .. k - 2], đảo [k - 1 .. n - 1], sau đó đảo toàn bộ [0 .. n - 1]
    swaps = 0
    swaps += reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)
    return swaps