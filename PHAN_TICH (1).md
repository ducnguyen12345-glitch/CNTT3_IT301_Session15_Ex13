# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices`: list số; `k`: int | Giá thấp thứ k | Xử lý theo điều kiện kiểm tra của đề bài |
| `kth_cheapest_v2` | `prices`: list số; `k`: int | Giá thấp thứ k | Xử lý theo điều kiện kiểm tra của đề bài |
| `reference_line` | `prices`: list số; `k`: int | Chuỗi hiển thị giá tham chiếu | Danh sách rỗng hoặc k không hợp lệ thì trả thông báo phù hợp |

**Lưu ý:** Không thay đổi danh sách ban đầu, giá trùng nhau vẫn được tính riêng. Không dùng `sort()`, `sorted()`, `min()`, `max()`.

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

**Thuật toán: Bubble Sort**

- Ý tưởng: Sắp xếp toàn bộ danh sách giá theo thứ tự tăng dần bằng cách so sánh hai phần tử liền kề và đổi chỗ nếu chúng sai thứ tự.
- Minh họa: `[259, 99, 149, 129]` → `[99, 129, 149, 259]`. Với `k = 2`, kết quả là `129`.
- Các bước:
  1. Sao chép danh sách giá ban đầu.
  2. Duyệt qua danh sách nhiều lượt.
  3. So sánh hai phần tử liền kề, đổi chỗ nếu phần tử trước lớn hơn phần tử sau.
  4. Sau khi sắp xếp, lấy phần tử tại vị trí `k - 1`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

**Thuật toán: Selection Sort từng phần**

- Ý tưởng: Mỗi lượt tìm phần tử nhỏ nhất trong phần chưa sắp xếp rồi đưa lên đầu. Chỉ thực hiện k lượt để tìm giá thấp thứ k, không cần sắp xếp toàn bộ danh sách.
- Minh họa: `[259, 99, 149, 129]`.
  - Lượt 1: `[99, 259, 149, 129]`.
  - Lượt 2: `[99, 129, 149, 259]`.
  - Với `k = 2`, kết quả là `129`.
- Các bước:
  1. Sao chép danh sách giá ban đầu.
  2. Tìm phần tử nhỏ nhất trong phần chưa sắp xếp.
  3. Đổi chỗ phần tử nhỏ nhất với phần tử ở đầu phần chưa sắp xếp.
  4. Lặp lại đúng k lượt.
  5. Lấy phần tử tại vị trí `k - 1`.

## 4. Số phép so sánh và số đo

Sử dụng dữ liệu ngẫu nhiên với `random.Random(13)`, k = 3. Số phép so sánh được đếm trực tiếp trong từng thuật toán. Thời gian được đo bằng `timeit`, mỗi thuật toán chạy 10 lần và lấy trung bình.

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|---:|---:|
| 1.000 | 497.085 | 2.994 | 27.9167 | 0.0714 |
| 2.000 | 1.995.172 | 5.994 | 124.7220 | 0.2959 |
| 4.000 | 7.997.259 | 11.994 | 483.8129 | 0.2916 |

Phiên bản Python, máy đo: Python 3.12.10

Nhận xét: Selection Sort từng phần có số phép so sánh và thời gian chạy thấp hơn đáng kể khi chỉ cần tìm giá thấp thứ 3.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1: Bubble Sort | Giải pháp 2: Selection Sort từng phần |
|---|---|---|
| Thời gian (Big-O) | O(n²), tốt nhất O(n) nhờ dừng sớm | O(nk) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Kết quả đo | 27.9167–483.8129 ms | 0.0714–0.2959 ms |
| Dễ đọc, dễ bảo trì | Dễ hiểu, đổi chỗ hai phần tử liền kề | Dễ hiểu, tìm phần tử nhỏ nhất từng lượt |
| Phù hợp bối cảnh | Phù hợp khi cần sắp xếp toàn bộ danh sách | Phù hợp khi chỉ cần tìm giá thấp thứ k và k nhỏ |

## 6. Lựa chọn và lý do

Chọn giải pháp 2: Selection Sort từng phần.

Lý do:
- Chỉ cần tìm k giá thấp nhất, không cần sắp xếp toàn bộ danh sách.
- Khi k nhỏ hơn nhiều so với n, số phép so sánh ít hơn đáng kể.
- Không làm thay đổi danh sách giá ban đầu.
- Phù hợp với yêu cầu tìm giá thấp thứ k của bài toán.

## 7. Chạy tay (k = 3)

Dữ liệu ban đầu:

`[259, 99, 149, 389, 129, 99, 459, 75, 199]`

**Giải pháp 1: Bubble Sort**

Sắp xếp toàn bộ danh sách tăng dần:

`[75, 99, 99, 129, 149, 199, 259, 389, 459]`

Giá thấp thứ 3 là `99`.

Số phép so sánh: `8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 36`.

**Giải pháp 2: Selection Sort từng phần**

| Lượt | Phần tử nhỏ nhất | Danh sách sau lượt |
|---|---:|---|
| Ban đầu | | `[259, 99, 149, 389, 129, 99, 459, 75, 199]` |
| 1 | 75 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 2 | 99 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 3 | 99 | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

Số phép so sánh: `8 + 7 + 6 = 21`.

Giá thấp thứ 3 là `99`.

**Kết luận:** Cả hai giải pháp đều trả về `99`. Selection Sort từng phần chỉ cần 21 phép so sánh, ít hơn Bubble Sort với 36 phép so sánh trong ví dụ này.