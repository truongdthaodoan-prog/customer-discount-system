DISCOUNT_RATE = 0.10
LOYAL_THRESHOLD = 50_000_000


def calculate_discount(total_year_purchase, order_value):
    if (
        total_year_purchase >= LOYAL_THRESHOLD
        or total_year_purchase + order_value >= LOYAL_THRESHOLD
    ):
        return order_value * DISCOUNT_RATE
    return 0


def calculate_order(customer_name, total_year_purchase, order_value):
    discount = calculate_discount(total_year_purchase, order_value)

    final_amount = order_value - discount
    loyal = discount > 0

    new_total_purchase = total_year_purchase + order_value

    print(f"\nKhách hàng: {customer_name}")
    print(f"Tổng mua hàng trước đơn: {total_year_purchase:,.0f} VNĐ")
    print(f"Giá trị đơn hàng: {order_value:,.0f} VNĐ")
    print(f"Khách hàng thân thiết: {'Có' if loyal else 'Không'}")
    print(f"Giảm giá: {discount:,.0f} VNĐ")
    print(f"Thanh toán: {final_amount:,.0f} VNĐ")
    print(f"Tổng mua hàng sau đơn: {new_total_purchase:,.0f} VNĐ")


if __name__ == "__main__":
    customer_name = input("Nhập tên khách hàng: ")
    total_year_purchase = float(
        input("Nhập tổng mua hàng trong năm hiện tại: ")
    )
    order_value = float(input("Nhập giá trị đơn hàng mới: "))

    calculate_order(
        customer_name,
        total_year_purchase,
        order_value
    )


