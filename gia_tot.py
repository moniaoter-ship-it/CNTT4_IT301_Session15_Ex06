def cheapest_k(prices, k):
    # Tra ve list rong neu k khong hop le
    if k <= 0:
        return []

    # Tao list moi, khong lam thay doi list goc
    result = prices.copy()

    if k > len(result):
        k = len(result)

    for i in range(k):
        min_index = i

        for j in range(i + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j

        result[i], result[min_index] = result[min_index], result[i]

    return result[:k]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
