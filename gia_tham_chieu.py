"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    numbers = prices.copy()
    n = len(numbers)

    for i in range(n-1):
        is_swapped = False
        for j in range(n-i-1):
            if numbers[j] > numbers[j+1]:
                temp = numbers[j]
                numbers[j] = numbers[j+1]
                numbers[j+1] = temp

                is_swapped = True

        if not is_swapped:
            break

    return numbers[k-1]

def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    numbers = prices.copy()
    n = len(numbers)

    for i in range(k):
        min_index = i
        for j in range(i+1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j

        temp = numbers[i]
        numbers[i] = numbers[min_index]
        numbers[min_index] = temp

    return numbers[k-1]

def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""
    if not prices:
        return "Không có sản phẩm"

    if k < 1 or k > len(prices):
        return f"k phải từ 1 đến {len(prices)}"

    price = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {price} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
