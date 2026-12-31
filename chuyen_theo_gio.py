"""Khung giờ đông chuyến của ứng dụng gọi xe Be: cửa sổ trượt k giờ, mỗi bước thêm một giờ và bỏ một giờ."""


def make_trips():
    """Có sẵn. Số chuyến xe mỗi giờ trong một ngày (phần tử đầu là giờ 0, phần tử cuối là giờ 23)."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260, 340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, hours):
    """Có sẵn. Số giờ của khung là số nguyên từ 1 đến hours; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= hours:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến %d" % hours)
    return int(t)


def window_sums(trips, k):
    """Tổng số chuyến của mọi khung k giờ liên tiếp (phần tử s là khung bắt đầu ở giờ s), tính bằng cửa sổ trượt. k không hợp lệ trả list rỗng."""
    if k <= 0 or k > len(trips):
        return []
    result = []
    window_sum = sum(trips[:k])
    result.append(window_sum) 

    for i in range(k, len(trips)):
        window_sum = window_sum - trips[i - k] + trips[i]
        result.append(window_sum)

    return result


def busiest(trips, k):
    """Khung k giờ đông nhất: trả (giờ bắt đầu, tổng số chuyến); nhiều khung bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    if k <= 0 or k > len(trips):
        return None
    window_sum = sum(trips[:k])
    max_sum = window_sum
    best_start = 0

    for i in range(k, len(trips)):
        window_sum = window_sum - trips[i - k] + trips[i]
        if window_sum > max_sum:
            max_sum = window_sum
            best_start = i - k + 1
    return (best_start, max_sum)


def quietest(trips, k):
    """Khung k giờ vắng nhất: trả (giờ bắt đầu, tổng số chuyến); bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    if k <= 0 or k > len(trips):
        return None
    window_sum = sum(trips[:k])
    min_sum = window_sum
    best_start = 0

    for i in range(k, len(trips)):
        window_sum = window_sum - trips[i - k] + trips[i]
        if window_sum < min_sum:
            min_sum = window_sum
            best_start = i -k +1
    return (best_start, min_sum)

def moving_average(trips, k):
    """Trung bình trượt k giờ: list số thực làm tròn 1 chữ số thập phân, mỗi phần tử ứng với một khung."""
    if k <= 0 or k > len(trips):
        return []

    window_sum = sum(trips[:k])
    result = [round(window_sum / k, 1)]

    for i in range(k, len(trips)):
        window_sum = window_sum - trips[i - k] + trips[i]
        result.append(round(window_sum / k, 1))

    return result