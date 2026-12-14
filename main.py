"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    draft = Draft()
    # Tạo nội dung ban đầu qua nghiệp vụ gõ để có thể hoàn tác từng từ.
    for initial_word in ["Chào", "anh", "Hùng"]:
        type_word(draft, initial_word)

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            # Kết thúc an toàn nếu đầu vào đã hết.
            print("Đã lưu bản nháp. Tạm biệt!")
            break

        try:
            if choice == "1":
                print(f"Tin nhắn: {draft.text()}")
            elif choice == "2":
                word = input("Từ: ")
                type_word(draft, word)
                print(f"Tin nhắn: {draft.text()}")
            elif choice == "3":
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            elif choice == "4":
                operation, word = undo(draft)
                print(f'Đã hoàn tác ({operation} "{word}"). Tin nhắn: {draft.text()}')
            elif choice == "5":
                operation, word = redo(draft)
                print(f'Đã làm lại ({operation} "{word}"). Tin nhắn: {draft.text()}')
            elif choice == "6":
                print("Đã lưu bản nháp. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except IndexError as error:
            # Bảo vệ vòng lặp menu trước lỗi ngăn xếp ngoài dự kiến.
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
