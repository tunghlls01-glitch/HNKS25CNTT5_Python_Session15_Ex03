available_seats = 50 #(Số lượng ghế trống ban đầu)
booked_place = 0
flight_revenue = 0.0 #(Tổng doanh thu ban đầu)
BASE_PRICE = 2000.0 #(Giá vé cơ bản, hằng số)
def cost_calculation(quantity_ticket, ticket_class):
    global BASE_PRICE
    price = 0
    if ticket_class == 1:
        price = BASE_PRICE 
    elif ticket_class == 2:
        price = BASE_PRICE * 1.5
    total_ticket = quantity_ticket * price
    val = total_ticket * 0.05
    total_price = total_ticket + val
    return total_ticket, val, total_price
def check_available_seats(quantity_ticket):
    global available_seats
    if quantity_ticket > available_seats:
        return False
    else:
        return True
def ticket_refund(quantity_ticket_refund):
    global available_seats
    global BASE_PRICE
    global flight_revenue
    check = quantity_ticket_refund + available_seats
    if check > 50:
        return False
    else:
        total = quantity_ticket_refund * (BASE_PRICE * 0.8)
        flight_revenue -= total
        return total
def flight_status():
    global available_seats
    global flight_revenue
    global booked_place
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_place}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")
def main():
    global available_seats
    global flight_revenue
    global BASE_PRICE
    global booked_place
    while True:
        print("""
            ============= SKYBOOKING SYSTEM =============
            Chuyến bay: VN2026 | Khởi hành: Hà Nội
            1. Đặt vé máy bay
            2. Hủy vé & Hoàn tiền
            3. Xem tình trạng chuyến bay
            4. Đóng hệ thống
            =============================================
            Chọn chức năng (1-4):
            """)
        choice = input("Mời bạn nhập chức năng: ")
        match choice:
            case "1":
                while True:
                    try:
                        quantity_ticket = int(input("nhập số lượng vé muốn mua : "))
                        if quantity_ticket <= 0:
                            print("Mời bạn nhập giá vé lớn hơn 0")
                            continue
                    except:
                        print("Nhập sai định dạng")
                        continue
                    break
                while True:
                    try:
                        ticket_class = int(input("nhập hạng vé (1 cho Economy, 2 cho Business): "))
                        if ticket_class != 1 and ticket_class !=2:
                            print("Mời bạn nhập lại chỉ nhập hãng 1 và 2")
                            continue
                    except:
                        print("Mời bạn nhập lại vì sai định dạng")
                        continue
                    break
                if ticket_class == 1:
                    status = "Economy"
                elif ticket_class == 2:
                    status = "Business"
                if check_available_seats(quantity_ticket) == False:
                    print("Không đủ ghế")
                    continue
                else:
                    total_ticket, val, total_price =  cost_calculation(quantity_ticket, ticket_class)
                    available_seats -= quantity_ticket
                    booked_place += quantity_ticket
                    flight_revenue += total_price
                    print("-> Xác nhận đặt chỗ:")
                    print(f"Số lượng: {quantity_ticket} | Hạng: {status}")
                    print(f"Tạm tính: ${total_ticket}")
                    print(f"Phí dịch vụ (5%): ${val}")
                    print(f"Tổng thanh toán: ${total_price}")
                    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
            case "2":
                print("--- HỦY VÉ & HOÀN TIỀN ---")
                while True:
                    try:
                        quantity_ticket_refund = int(input("nhập số lượng vé muốn hủy : "))
                        if quantity_ticket_refund <= 0:
                            print("Mời bạn nhập giá vé lớn hơn 0")
                            continue
                    except:
                        print("Nhập sai định dạng")
                        continue
                    break
                save_check = ticket_refund(quantity_ticket_refund)
                if save_check: 
                    available_seats += quantity_ticket_refund

                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${save_check} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
                else:
                    print("Quá số lượng vé hoàn")
            case "3":
                flight_status()
            case "4":
                print("Thoát chương trình")
                break
            case _:
                print("không có chức năng cần")
main()