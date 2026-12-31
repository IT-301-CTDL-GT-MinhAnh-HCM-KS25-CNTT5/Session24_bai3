
"""Chương trình menu dòng lệnh xem khung giờ đông chuyến của Be. Chạy: python main.py"""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Có sẵn. Khung bắt đầu ở giờ start, dài k giờ -> '17h-19h'."""
    return "%dh-%dh" % (start, start + k - 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    trips = make_trips()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("Có %d giờ" % len(trips))
            for i in range(len(trips)):
                print("%dh: %d chuyến" % (i, trips[i]))

        elif choice in ("2", "3", "4"):
            try:
                k = check_window(
                    input("Nhập số giờ của khung (1-24): "),
                    len(trips)
                )

                if choice == "2":
                    result = busiest(trips, k)
                    print("Khung giờ đông nhất: %s - %d chuyến" %
                          (span(result[0], k), result[1]))

                elif choice == "3":
                    result = quietest(trips, k)
                    print("Khung giờ vắng nhất: %s - %d chuyến" %
                          (span(result[0], k), result[1]))

                elif choice == "4":
                    result = moving_average(trips, k)
                    for i in range(len(result)):
                        print("%s: %.1f chuyến/giờ" %
                              (span(i, k), result[i]))

            except ValueError as e:
                print("Lỗi: %s" % e)

        elif choice == "5":
            print("Kết thúc chương trình.")
            break

        else:
            print("Lỗi: Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
