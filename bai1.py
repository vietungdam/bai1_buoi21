import logging

logging.basicConfig(
    filename='momo_transactions.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

balance = 0

def deposit():
    global balance
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    try:
        amount_input = input("Nhập số tiền cần nạp: ")
        amount = float(amount_input)
        
        if amount <= 0:
            raise ValueError("InvalidAmountError")
        
        balance += amount
        print(f"\nNạp tiền thành công: +{int(amount):,} VND")
        print(f"Số dư hiện tại: {int(balance):,} VND")
        
        logging.info(f"Deposit successful: +{int(amount)} VND. Current Balance: {int(balance)}")

    except ValueError as e:
        if str(e) == "InvalidAmountError":
            print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f"InvalidAmountError: Attempted to process {amount_input} VND.")
        else:
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for deposit.")

def transfer():
    global balance
    print("\n--- CHUYỂN TIỀN ---")
    try:
        phone = input("Nhập số điện thoại người nhận: ")
        if len(phone) != 10 or not phone.isdigit():
            print("Lỗi: Số điện thoại không hợp lệ (phải gồm 10 số).")
            return

        amount_input = input("Nhập số tiền cần chuyển: ")
        amount = float(amount_input)
        
        if amount <= 0:
            raise ValueError("InvalidAmountError")
        
        if amount > balance:
            raise ValueError("InsufficientBalanceError")

        if amount >= 10000000:
            logging.warning(f"High value transaction detected: {int(amount)} VND to {phone}")

        balance -= amount
        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {int(amount):,} VND")
        print(f"Số dư còn lại: {int(balance):,} VND")
        
        logging.info(f"Transfer successful: -{int(amount)} VND to {phone}. Current Balance: {int(balance)}")

    except ValueError as e:
        if str(e) == "InvalidAmountError":
            print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
            logging.error(f"InvalidAmountError: Attempted to process {amount_input} VND.")
        elif str(e) == "InsufficientBalanceError":
            print("\nGiao dịch thất bại: Số dư của bạn không đủ.")
            print(f"Số dư hiện tại: {int(balance):,} VND")
            logging.error(f"InsufficientBalanceError: Attempted to transfer {int(amount)} VND with balance {int(balance)} VND.")
        else:
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for transfer.")

def check_balance():
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {int(balance):,} VND")
    logging.info(f"Balance checked. Current Balance: {int(balance)}")

def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")

def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            deposit()
        elif choice == '2':
            transfer()
        elif choice == '3':
            check_balance()
        elif choice == '4':
            print("\nCảm ơn bạn đã sử dụng dịch vụ")
            logging.info("System shutdown")
            break
        else:
            print("\nLỗi: Chức năng không tồn tại. Vui lòng chọn lại!")

if __name__ == "__main__":
    main()