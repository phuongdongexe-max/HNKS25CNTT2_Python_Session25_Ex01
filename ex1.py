class BankAccount:
    # 1. Class Attributes: Thuộc tính chung của toàn hệ thống
    bank_name = "Vietcombank"
    transaction_fee = 2000

    # 2. Instance Attributes & Initialization
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name  # Tự động kích hoạt setter của account_name
        self.__balance = 0                # Đóng gói (Name mangling)

    # 3. Tính Đóng Gói (Encapsulation)
    
    # Decorator biến method thành read-only attribute (chỉ cho phép xem)
    @property
    def balance(self):
        return self.__balance

    # Decorator getter cho account_name
    @property
    def account_name(self):
        return self._account_name

    # Decorator setter chứa logic tiền xử lý và bẫy lỗi (Edge Case 3)
    @account_name.setter
    def account_name(self, new_name):
        if not new_name or not new_name.strip():
            raise ValueError("Tên tài khoản không được để trống")
        self._account_name = new_name.strip().upper()

    # 4. Class Method & Static Method
    
    # Decorator cho hàm độc lập không truy cập self hay cls
    @staticmethod
    def validate_account_number(account_number):
        return isinstance(account_number, str) and account_number.isdigit() and len(account_number) == 10

    # Decorator cho hàm tương tác với Class Attributes thông qua tham số cls
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            raise ValueError("Phí giao dịch không được âm")
        cls.transaction_fee = new_fee

    # 5. Instance Methods
    
    def deposit(self, amount):
        # Bẫy 1 - Số tiền giao dịch không hợp lệ
        if amount <= 0:
            raise ValueError("Số tiền giao dịch phải lớn hơn 0")
        self.__balance += amount

    def withdraw(self, amount):
        # Bẫy 1 - Số tiền giao dịch không hợp lệ
        if amount <= 0:
            raise ValueError("Số tiền giao dịch phải lớn hơn 0")
            
        total_deduction = amount + self.transaction_fee
        
        # Bẫy 2 - Số dư không đủ
        if self.__balance < total_deduction:
            raise ValueError("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            
        self.__balance -= total_deduction

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,.0f} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,.0f} VND")

def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        # Bẫy 4 - Thao tác khi chưa có đối tượng
        if choice in ['2', '3', '4'] and current_account is None:
            print("\nHệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            continue

        match choice:
            case '1':
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                acc_number = input("Nhập số tài khoản 10 chữ số: ").strip()
                
                if not BankAccount.validate_account_number(acc_number):
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                    continue
                
                acc_name = input("Nhập tên chủ tài khoản: ")
                
                try:
                    current_account = BankAccount(acc_number, acc_name)
                    print("Mở tài khoản thành công!")
                    print(f"Số tài khoản: {current_account.account_number}")
                    print(f"Tên chủ tài khoản: {current_account.account_name}")
                except ValueError as e:
                    print(e)

            case '2':
                current_account.display_info()

            case '3':
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                tx_type = input("Chọn loại giao dịch (1-2): ").strip()
                
                if tx_type not in ['1', '2']:
                    print("Lựa chọn không hợp lệ.")
                    continue
                    
                try:
                    amount = float(input("Nhập số tiền giao dịch: "))
                    
                    if tx_type == '1':
                        current_account.deposit(amount)
                        print(f"Nạp tiền thành công: +{amount:,.0f} VND")
                        print(f"Số dư mới: {current_account.balance:,.0f} VND")
                        
                    elif tx_type == '2':
                        current_account.withdraw(amount)
                        print(f"Rút tiền thành công: -{amount:,.0f} VND")
                        print(f"Phí giao dịch: {BankAccount.transaction_fee:,.0f} VND")
                        print(f"Số dư mới: {current_account.balance:,.0f} VND")
                        
                except ValueError as e:
                    # Bắt lỗi ValueError từ Class hoặc lỗi ép kiểu float
                    if "could not convert" in str(e):
                        print("Số tiền nhập vào phải là một số hợp lệ.")
                    else:
                        print(e)
                    print(f"Số dư mới: {current_account.balance:,.0f} VND")

            case '4':
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                try:
                    current_account.account_name = new_name
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
                except ValueError as e:
                    print(e)

            case '5':
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,.0f} VND")
                try:
                    new_fee = float(input("Nhập phí giao dịch mới: "))
                    BankAccount.update_transaction_fee(new_fee)
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,.0f} VND")
                except ValueError as e:
                    if "could not convert" in str(e):
                        print("Phí giao dịch phải là một số.")
                    else:
                        print(e)
                    print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,.0f} VND")

            case '6':
                print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

# Khởi chạy chương trình
if __name__ == "__main__":
    main()