# **Phân tích lỗi: dải Giá tốt**

## **1. Chạy tay k = 3**

| Lượt    | min_index | List sau lượt                            |
| --------- | --------- | ------------------------------------------ |
| Ban đầu | -         | [259, 99, 149, 389, 129, 99, 459, 75, 199] |
| 1         | 7         | [75, 99, 149, 389, 129, 99, 459, 259, 199] |
| 2         | 2         | [75, 99, 149, 389, 129, 99, 459, 259, 199] |
| 3         | 5         | [75, 99, 99, 389, 129, 149, 459, 259, 199] |

## **2. Lỗi đổi list gốc**

Dòng đổi chỗ hai phần tử làm thay đổi list ban đầu. Sửa bằng cách dùng `prices.copy()` rồi sắp xếp trên list mới.

## **3. Lỗi với k âm**

Với k = -2, vòng for chạy 0 lượt nhưng `prices[:-2]` vẫn lấy các phần tử trừ 2 phần tử cuối. Với k = 0 thì kết quả là list rỗng.

## **4. Lỗi khi k lớn hơn số món**

Với 4 món và k = 10, lỗi xảy ra ở lượt thứ 5 vì chương trình truy cập vị trí thứ 4 không tồn tại. Cần giới hạn k không lớn hơn số phần tử.

## **5. Số phép so sánh của k lượt**

Công thức: k × n - k × (k + 1) / 2.

Với n = 2000, k = 5:

1999 + 1998 + 1997 + 1996 + 1995 = 9985 phép so sánh.

Nếu xếp cả list thì cần 1.999.000 phép so sánh.

## **6. Khi nào chạy k lượt**

Nên chạy k lượt khi chỉ cần lấy một số ít giá nhỏ nhất. Nếu cần lấy tất cả thì xếp cả list. Hai cách có số phép so sánh bằng nhau khi k = n.

## **7. Bộ nhớ phụ**

Bộ nhớ phụ là O(n) vì phải tạo thêm một list bằng `copy()`. Có thể lưu vị trí các phần tử nhỏ nhất vào list riêng để không phải sao chép toàn bộ list.

## **8. Bộ dữ liệu thử**

| Dữ liệu                   | Kết quả mong đợi | Kết quả sau khi sửa |
| --------------------------- | -------------------- | ---------------------- |
| [], k = 3                   | []                   | []                     |
| [50, 20, 30], k = 0         | []                   | []                     |
| [50, 20, 30], k = -2        | []                   | []                     |
| [120, 80, 95, 60], k = 10   | [60, 80, 95, 120]    | [60, 80, 95, 120]      |
| [50, 20, 20, 40, 20], k = 3 | [20, 20, 20]         | [20, 20, 20]           |
