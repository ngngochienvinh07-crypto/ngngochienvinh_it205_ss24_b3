"""
Câu 1: Tại sao point_value_vnd phải là Class Attribute?
point_value_vnd là tỷ giá quy đổi điểm dùng chung cho toàn bộ hệ thống thẻ thành viên.
Ví dụ:
Thẻ RC01: 1 điểm = 1.000 VNĐ
Thẻ RC02: 1 điểm = 1.000 VNĐ
Thẻ RC03: 1 điểm = 1.000 VNĐ
Nếu khai báo:
self.point_value_vnd = 1000
thì mỗi đối tượng sẽ sở hữu một bản sao riêng của tỷ giá.
Khi chương trình thực hiện chức năng 5:
MemberCard.update_point_value(2000)
sẽ phải cập nhật từng đối tượng một, rất dễ xảy ra trường hợp:
RC01 = 2000
RC02 = 1000
RC03 = 1000
làm dữ liệu mất đồng nhất.
Ngược lại, khi dùng Class Attribute:
class MemberCard:
    point_value_vnd = 1000
mọi thẻ đều dùng chung một giá trị.
Khi thay đổi:
MemberCard.point_value_vnd = 2000
toàn bộ hệ thống tự động áp dụng tỷ giá mới.
Câu 2: Tại sao is_valid_card_id() nên dùng @staticmethod?
Phương thức này chỉ kiểm tra chuỗi mã thẻ có đúng định dạng hay không.
Nó:
Không sử dụng self
Không sử dụng cls
Không phụ thuộc vào dữ liệu của bất kỳ đối tượng nào
Ví dụ:
MemberCard.is_valid_card_id("RC01")
Hoàn toàn có thể thực hiện trước khi tạo object.
Nếu tạo object trước rồi mới kiểm tra:card = MemberCard("RCXXX", "A") thì dữ liệu sai đã lọt vào hệ thống.
Do đó phải kiểm tra:
if MemberCard.is_valid_card_id(card_id):
    card = MemberCard(...)
rồi mới khởi tạo đối tượng.
Câu 3: Encapsulation với __points giải quyết vấn đề gì?
Điểm thưởng là dữ liệu quan trọng của cửa hàng.
Nếu để:self.points = 100
bất kỳ ai cũng có thể sửa: card.points = 999999 hoặc: card.points = -500 gây gian lận.
Sử dụng Name Mangling:
self.__points giúp che giấu dữ liệu khỏi truy cập trực tiếp.
Điểm chỉ được thay đổi thông qua:
earn_points()
redeem_points()
=> mọi thay đổi đều đi qua quy tắc nghiệp vụ của hệ thống.
"""
class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, customer_name, points=0):
        self.card_id = card_id
        self.customer_name = customer_name.title()
        self.__points = points
        self.__tier = "VIP" if points >= 100 else "Standard"
    @property
    def points(self):
        return self.__points
    @property
    def tier(self):
        return self.__tier
    @staticmethod
    def is_valid_card_id(card_id):
        return (len(card_id) == 4 and card_id.startswith("RC") and card_id[2:].isdigit())
    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value
    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000
        old_tier = self.__tier
        self.__points += earned_points
        if self.__points >= 100:
            self.__tier = "VIP"
        upgraded = old_tier != self.__tier
        return earned_points, upgraded
    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0
        if points_to_use > self.__points:
            return False, 0
        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        return True, discount
cards_database = [
    MemberCard("RC01", "Nguyen Van A", 150),
    MemberCard("RC02", "Tran Thi B", 20)
]
while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")
    print("================================================")
    choice = input("Chọn chức năng (1-6): ")
    match choice:
        case "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Chưa có thẻ thành viên nào.")
            else:
                for i, card in enumerate(cards_database, 1):
                    print(f"{i}. Mã: {card.card_id} | Tên: {card.customer_name} | Điểm: {card.points} | Hạng: {card.tier}")
        case "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip()
            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ!")
                print("Định dạng đúng: RC01, RC99...")
                continue
            duplicate = False
            for card in cards_database:
                if card.card_id == card_id:
                    duplicate = True
                    break
            if duplicate:
                print("Mã thẻ đã tồn tại trong hệ thống!")
                continue
            customer_name = input("Nhập tên khách hàng: ")
            new_card = MemberCard(card_id, customer_name)
            cards_database.append(new_card)
            print("\nĐăng ký thẻ thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.customer_name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")
        case "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ")
            card_found = None
            for card in cards_database:
                if card.card_id == card_id:
                    card_found = card
                    break
            if card_found is None:
                print("Không tìm thấy thẻ!")
                continue
            bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
            earned, upgraded = card_found.earn_points(bill_amount)
            print(f"\nKhách hàng: {card_found.customer_name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {card_found.points}")
            if upgraded:
                print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            print(f"Hạng thẻ hiện tại: {card_found.tier}")
        case "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            card_id = input("Nhập mã thẻ: ")
            card_found = None
            for card in cards_database:
                if card.card_id == card_id:
                    card_found = card
                    break
            if card_found is None:
                print("Không tìm thấy thẻ!")
                continue
            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
            current_points = card_found.points
            success, discount = card_found.redeem_points(points_to_use)
            if success:
                print(f"\nĐã trừ {points_to_use} điểm.")
                print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
                print(f"Số điểm còn lại: {card_found.points}")
                print(f"Hạng thẻ hiện tại: {card_found.tier}")
            else:
                print("\nKhông thể đổi điểm!")
                if points_to_use <= 0:
                    print("Số điểm phải lớn hơn 0.")
                else:
                    print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
                print(f"Điểm hiện tại của khách: {current_points}")
                print(f"Số điểm sau giao dịch: {card_found.points}")
        case "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
            if new_value <= 0:
                print("Tỷ giá phải lớn hơn 0!")
                continue
            MemberCard.update_point_value(new_value)
            print("\nCập nhật tỷ giá thành công!")
            print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        case "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")