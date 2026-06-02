""" 
1. Trong lời gọi hàm calculate_final_price(100000, 15000, 0.1):
    15000 được gán cho tham số discount
    0.1 được gán cho tham số shipping_fee

2. Công thức trở thành:
    100000 - (100000 * 15000) + 0.1
    Phép nhân 100000 * 15000 = 1.500.000.000 quá lớn nên kết quả cuối là số âm

3. final_payment = order_total + 5000 gây lỗi TypeError khi order_total không phải là số (ví dụ nhận giá trị None)

4. order_total mang giá trị trả về từ hàm. Nếu hàm không có return total thì nó sẽ nhận giá trị None

5.
    print(total): chỉ hiển thị kết quả ra màn hình
    return total: trả kết quả về nơi gọi hàm để tiếp tục sử dụng
 """

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1 , 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)