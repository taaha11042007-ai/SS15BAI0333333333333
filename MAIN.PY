MAX_CAPACITY = 50
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def calculate_ticket_fare(quantity, ticket_type):
    if ticket_type == 1:
        unit_price = BASE_PRICE
    else:
        unit_price = BASE_PRICE * 1.5

    subtotal = quantity * unit_price
    service_fee = subtotal * 0.05
    total_payment = subtotal + service_fee
    
    print("-> Xac nhan dat cho:")
    print(f"So luong: {quantity} | Hang: {'Economy' if ticket_type == 1 else 'Business'}")
    print(f"Tam tinh: ${subtotal:.1f}")
    print(f"Phi dich vu (5%): ${service_fee:.1f}")
    print(f"Tong thanh toan: ${total_payment:.1f}")
    
    return total_payment

def book_tickets(quantity, total_payment):
    global available_seats, flight_revenue
    
    if quantity > available_seats:
        print(f"Loi: Rat tiec, chuyen bay chi con {available_seats} cho trong.")
        return False
        
    available_seats -= quantity
    flight_revenue += total_payment
    print(f"Dat ve thanh cong! Ghe trong con lai: {available_seats}")
    return True

def cancel_tickets(quantity):
    global available_seats, flight_revenue
    
    if available_seats + quantity > MAX_CAPACITY:
        print("Loi: So luong ve huy vuot qua so ve da ban ra.")
        return 0.0
        
    refund_amount = quantity * (BASE_PRICE * 0.8)
    available_seats += quantity
    flight_revenue -= refund_amount
    
    return refund_amount

def display_flight_status():
    booked_seats = MAX_CAPACITY - available_seats
    print("\n--- TINH TRANG CHUYEN BAY VN2026 ---")
    print(f"Suc chua toi da: {MAX_CAPACITY}")
    print(f"Ghe da dat: {booked_seats}")
    print(f"Ghe trong: {available_seats}")
    print(f"Tong doanh thu hien tai: ${flight_revenue:.1f}")

def display_menu():
    print("\n============= SKYBOOKING SYSTEM =============")
    print("Chuyen bay: VN2026 | Khoi hanh: Ha Noi")
    print("1. Dat ve may bay")
    print("2. Huy ve & Hoan tien")
    print("3. Xem tinh trang chuyen bay")
    print("4. Dong he thong")
    print("=============================================")

def main():
    while True:
        display_menu()
        choice = input("Chon chuc nang (1-4): ").strip()
        
        if choice == "1":
            print("\n--- DAT VE MAY BAY ---")
            try:
                quantity = int(input("Nhap so luong ve: ").strip())
                if quantity <= 0:
                    print("Loi: So luong ve phai lon hon 0.")
                    continue
                    
                ticket_type = int(input("Chon hang ve (1: Economy, 2: Business): ").strip())
                if ticket_type not in [1, 2]:
                    print("Loi: Hang ve khong hop le (Chi chon 1 hoac 2).")
                    continue
                
                payment = calculate_ticket_fare(quantity, ticket_type)
                book_tickets(quantity, payment)
                
            except ValueError:
                print("Loi: Du lieu nhap vao phai la so nguyen.")
                
        elif choice == "2":
            print("\n--- HUY VE & HOAN TIEN ---")
            try:
                quantity = int(input("Nhap so luong ve muon huy: ").strip())
                if quantity <= 0:
                    print("Loi: So luong ve muon huy phai lon hon 0.")
                    continue
                    
                refund = cancel_tickets(quantity)
                if refund > 0:
                    print(f"Huy ve thanh cong. He thong da hoan lai: ${refund:.1f} (80% gia co ban).")
                    print(f"Ghe trong hien tai: {available_seats}")
                    
            except ValueError:
                print("Loi: Du lieu nhap vao phai la so nguyen.")
                
        elif choice == "3":
            display_flight_status()
            
        elif choice == "4":
            print("Cam on ban da su dung he thong!")
            break
        else:
            print("Loi: Lua chon khong hop le, vui lon nhap lai tu 1 den 4.")

if __name__ == "__main__":
    main()