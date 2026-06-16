import re

class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này.")
            return
        self.profiles.append(profile_name.strip())
        print(f"Đã thêm người xem: {profile_name}")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công! Gói hiện tại: {self.__plan}")
        else:
            print("Gói cước không hợp lệ! Vui lòng chọn Basic, Standard hoặc Premium.")

    def display_info(self):
        print(f"| Email: {self.email}")
        print(f"| Mật khẩu: {self.password}")
        print(f"| Gói cước: {self.plan}")
        print(f"| Danh sách Profile: {', '.join(self.profiles) if self.profiles else 'Trống'}")


def handle_register():
    print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
    email = input("Nhập Email: ").strip()
    
    if not NetflixAccount.validate_email(email):
        print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
        return None
        
    account = NetflixAccount(email)
    
    while True:
        password = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
        try:
            account.password = password
            break
        except ValueError as e:
            print(f"Lỗi bảo mật: {e}! Vui lòng nhập lại.")
            
    print("Đăng ký tài khoản Netflix thành công!")
    return account


def handle_view_account(account):
    print("\n--- THÔNG TIN TÀI KHOẢN ---")
    if account is None:
        print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
        return
    account.display_info()


def handle_add_profile(account):
    print("\n--- THÊM NGƯỜI XEM (PROFILE) ---")
    if account is None:
        print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
        return
    print(f"Giới hạn Profile hiện tại của hệ thống: {NetflixAccount.max_profiles}")
    profile_name = input("Nhập tên người xem mới: ")
    account.add_profile(profile_name)


def handle_upgrade_plan(account):
    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
    if account is None:
        print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")
        return
    print(f"Gói cước hiện tại của bạn: {account.plan}")
    print("Các gói cước khả dụng: Basic, Standard, Premium")
    new_plan = input("Nhập tên gói cước muốn đổi: ").strip().title()
    account.upgrade_plan(new_plan)


def handle_update_policy():
    print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN) ---")
    try:
        new_limit = int(input("Nhập giới hạn số lượng Profile tối đa mới: ").strip())
        if new_limit <= 0:
            print("Giới hạn số lượng phải lớn hơn 0!")
            return
        NetflixAccount.update_max_profiles(new_limit)
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")
    except ValueError:
        print("Lỗi dữ liệu: Giới hạn phải là một số nguyên!")


def main():
    current_account = None

    while True:
        print("===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                current_account = handle_register()
            case "2":
                handle_view_account(current_account)
            case "3":
                handle_add_profile(current_account)
            case "4":
                handle_upgrade_plan(current_account)
            case "5":
                handle_update_policy()
            case "6":
                print("\nCảm ơn bạn đã sử dụng hệ thống quản lý tài khoản Netflix!")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 6.")

main()