max_seat = 50
available_seats = 50
flight_revenue = 0.0 
base_price = 2000.0
current_amount_ticket = 0

def check_space(prompt):
    while True:
        value = input (prompt)
        if len(value) == 0:
            print ("Không được để trống!")
        else:
            return value

def change_into_int(prompt):
    while True:
        value = check_space(prompt)
        if value.isdigit() == True:
            value = int(value)
            if value > 0:
                return value
            else:
                print ("Dữ liệu phải lớn hơn 0!")
        else:
            print ("Dữ liệu đầu vào không hợp lệ!")


def book_ticket():
    global base_price
    global available_seats
    global flight_revenue
    global current_amount_ticket
    print ("--- ĐẶT VÉ MÁY BAY ---")
    amount_ticket = change_into_int("Nhập số lượng vé: ")
    if amount_ticket > available_seats or available_seats == 0:
        print (f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
    else:
        while True:
            type_ticket = check_space ("Chọn hạng vé (1: Economy, 2: Business): ")
            if type_ticket == "1" or type_ticket == "2":
                break
            else:
                print ("Vui lòng nhập lại lựa chọn!")
                
        match type_ticket:
            case "1":
                price = base_price
                rank = "Economy"
            case "2":
                price = base_price * 1.5
                rank = "Business"
        temporary_money = amount_ticket * price
        cost_service = temporary_money * 0.05
        total = (price * amount_ticket) + cost_service
        available_seats -= amount_ticket
        flight_revenue += total
        current_amount_ticket += amount_ticket

        print ("==> Xác nhận đặt chỗ:")
        print (f"Số lượng: {amount_ticket} | Hạng: {rank}")
        print (f"Tạm tính: ${temporary_money:.1f}")
        print (f"Phí dịch vụ (5%): ${cost_service:.1f}")
        print (f"Tổng thanh toán: ${total:.1f}")
        print (f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def cancel_ticket():
    global current_amount_ticket
    global available_seats
    global base_price
    global flight_revenue

    if current_amount_ticket == 0:
        print ("Chưa đặt vé!") 
    else:
        while True:
            print ("--- HỦY VÉ & HOÀN TIỀN ---") 
            cancel_amount = change_into_int("Nhập số vé muốn hủy: ")
            if cancel_amount > current_amount_ticket:
                print ("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
            else:
                break
        refund_money = cancel_amount * (base_price * 0.8)
        available_seats += cancel_amount
        current_amount_ticket -= cancel_amount
        flight_revenue -= refund_money
        print (f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_money:.1f} (80% giá cơ bản).")
        print (f"Ghế trống hiện tại: {available_seats}")
        
def status_flight():
    print ("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print (f"Sức chứa tối đa: {max_seat}")
    print (f"Ghế đã đặt: {current_amount_ticket}")
    print (f"Ghế trống: {available_seats}")
    print (f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print ("""
            ============= SKYBOOKING SYSTEM =============
        Chuyến bay: VN2026 | Khởi hành: Hà Nội
        1. Đặt vé máy bay
        2. Hủy vé & Hoàn tiền
        3. Xem tình trạng chuyến bay
        4. Đóng hệ thống
        =============================================""")

        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                book_ticket()
            case "2":
                cancel_ticket()
            case "3":
                status_flight()
            case "4":
                print ("Thoát chương trình!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()