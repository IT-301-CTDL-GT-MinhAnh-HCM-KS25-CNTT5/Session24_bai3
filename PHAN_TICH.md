
# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem số chuyến từng giờ | Không nhập thêm; `trips` (list[int]) | Số chuyến từ giờ 0 đến giờ 23 | Không có |
| Khung giờ đông nhất | `k` (int, từ 1 đến 24) | Khoảng giờ và tổng số chuyến lớn nhất | `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` |
| Khung giờ vắng nhất | `k` (int, từ 1 đến 24) | Khoảng giờ và tổng số chuyến nhỏ nhất | `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` |
| Trung bình trượt | `k` (int, từ 1 đến 24) | Trung bình số chuyến của từng khung, làm tròn 1 chữ số thập phân | `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` |
| Thoát | Lựa chọn menu (str) | In thông báo kết thúc chương trình | Không có |
| Chọn sai menu | Lựa chọn menu (str) | Không có kết quả | `Lỗi: Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Chương trình gọi `make_trips()` để lấy danh sách số chuyến của 24 giờ trong ngày.
2. Gọi `show_menu()` để hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn từ bàn phím bằng `input()`.
4. Nếu chọn 1, duyệt danh sách và in số chuyến từng giờ.
5. Nếu chọn 2, 3 hoặc 4:
   - Nhập số giờ `k`.
   - Gọi `check_window()` để kiểm tra dữ liệu.
   - Chọn 2: gọi `busiest()` tìm khung đông nhất.
   - Chọn 3: gọi `quietest()` tìm khung vắng nhất.
   - Chọn 4: gọi `moving_average()` tính trung bình từng khung.
   - Dùng `span()` chuyển vị trí bắt đầu thành khoảng giờ.
6. Nếu dữ liệu nhập không hợp lệ, `except ValueError` bắt lỗi và in thông báo.
7. Nếu chọn 5, kết thúc chương trình bằng `break`.
8. Nếu chọn sai chức năng, in thông báo lỗi và quay lại menu.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

Dữ liệu: `trips = [40, 25, 15, 10, 20, 60, 180, ...]`

- Bước 1: Kiểm tra `k`, nếu `k <= 0` hoặc `k > len(trips)` thì trả `[]`.
- Bước 2: Tính tổng cửa sổ đầu tiên bằng `sum(trips[:k])`.
- Bước 3: Thêm tổng đầu tiên vào danh sách kết quả.
- Bước 4: Duyệt từ vị trí `k` đến hết danh sách.
- Bước 5: Bỏ phần tử đầu cửa sổ cũ, thêm phần tử mới vào cuối.
- Bước 6: Lưu tổng mới vào danh sách kết quả.
- Bước 7: Trả về danh sách tổng của tất cả cửa sổ.

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---:|
| 0h-2h | 0h: 40, 1h: 25, 2h: 15 | Không có | 80 |
| 1h-3h | 3h: 10 | 0h: 40 | 50 |
| 2h-4h | 4h: 20 | 1h: 25 | 45 |
| 3h-5h | 5h: 60 | 2h: 15 | 90 |
| 4h-6h | 6h: 180 | 3h: 10 | 260 |
| 5h-7h | 7h: 420 | 4h: 20 | 660 |

**Lưu đồ xử lý:**

```text
Bắt đầu
   |
Kiểm tra k hợp lệ?
   |
   +-- Không --> Trả về []
   |
   +-- Có
        |
   Tính tổng k phần tử đầu
        |
   Lưu tổng vào result
        |
   Duyệt i từ k đến n-1
        |
   Bỏ trips[i-k]
   Thêm trips[i]
        |
   Cập nhật window_sum
        |
   Thêm tổng vào result
        |
   Hết vòng lặp?
        |
   Trả về result
        |
      Kết thúc
```

## 4. Số khung; dấu so sánh trong busiest

Với danh sách có `n = 24` phần tử và khung có `k` giờ liên tiếp:

- Số khung được tạo: `n - k + 1`.
- Khung đầu tiên bắt đầu ở giờ 0.
- Khung cuối cùng bắt đầu ở giờ `n - k`.
- Với `k = 3`, số khung là `24 - 3 + 1 = 22`.

**Dấu so sánh trong hàm busiest:**

```python
if window_sum > max_sum:
```

- Dùng dấu `>` để chỉ cập nhật khi tổng mới lớn hơn tổng lớn nhất hiện tại.
- Nếu tổng bằng nhau, không cập nhật `best_start`.
- Vì vậy, chương trình giữ lại khung xuất hiện sớm nhất.

**Trong hàm quietest:**

```python
if window_sum < min_sum:
```

Dùng dấu `<` để chỉ cập nhật khi tổng mới nhỏ hơn tổng nhỏ nhất hiện tại. Nếu bằng nhau, giữ lại khung xuất hiện sớm nhất.

## 5. Số phép cộng và Big-O

**Hàm window_sums:**

- Tính tổng cửa sổ đầu tiên: `k - 1` phép cộng.
- Mỗi cửa sổ tiếp theo: 1 phép trừ và 1 phép cộng.
- Có `n - k` cửa sổ tiếp theo.
- Tổng số phép cộng và trừ tăng tuyến tính theo `n`.

**Độ phức tạp các hàm:**

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `window_sums()` | O(n) | O(n) |
| `busiest()` | O(n) | O(1) |
| `quietest()` | O(n) | O(1) |
| `moving_average()` | O(n) | O(n) |

**Giải thích:**

- Các hàm đều tính tổng cửa sổ đầu tiên một lần, sau đó trượt cửa sổ bằng cách bỏ phần tử cũ và thêm phần tử mới.
- Mỗi bước chỉ thực hiện số phép toán cố định nên thời gian là O(n).
- `window_sums()` và `moving_average()` cần danh sách kết quả nên bộ nhớ phụ là O(n).
- `busiest()` và `quietest()` chỉ lưu tổng hiện tại, tổng tốt nhất và vị trí bắt đầu nên bộ nhớ phụ là O(1).

**Kết luận:** Sliding Window giúp giảm thời gian từ O(n × k) của cách tính lại từng cửa sổ xuống O(n), phù hợp để phân tích số chuyến xe theo các khung giờ liên tiếp.
