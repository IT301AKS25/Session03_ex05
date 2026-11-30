
"""Chương trình menu nhật ký quẹt thẻ Viettel Tower."""

from quet_the import (
    make_logs, to_text, latest, add_swipe,
    count_card, busiest_hour, benchmark
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: Xem các lượt gần nhất."""
    k_text = input("Số lượt cần xem: ")

    try:
        k = int(k_text)

        result = latest(logs, k)

        if k > len(logs):
            k = len(logs)

        for i, log in enumerate(result, 1):
            print(f"{i}. {to_text(log[1])} | {log[0]}")

    except ValueError as error:
        if str(error) == "Số lượt phải là số nguyên dương":
            print(f"Lỗi: {error}")
        else:
            print("Lỗi: Số lượt phải là số nguyên dương")


def add_menu(logs):
    """Chức năng 2: Ghi lượt quẹt mới."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        new_log = add_swipe(logs, card, time_text)

        print(
            f"Đã ghi lượt {new_log[0]} lúc "
            f"{to_text(new_log[1])}. Tổng {len(logs)} lượt."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Chức năng 3: Tra cứu."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")

    choice = input("Chọn tra cứu: ")

    if choice == "1":
        card = input("Mã thẻ: ")

        count = count_card(logs, card)

        print(f"Thẻ {card.strip().upper()} quẹt {count} lượt.")

    elif choice == "2":
        hour, count = busiest_hour(logs)

        if hour is None:
            print("Nhật ký chưa có lượt quẹt.")
        else:
            print(
                f"Giờ đông nhất: {hour:02d}:00-"
                f"{hour:02d}:59 với {count} lượt."
            )

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: Đo hiệu năng."""
    results = benchmark(SIZES)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = None
    previous_hour = None

    for n, count_ms, hour_ms in results:

        if previous_count is None:
            print(f"{n} | {count_ms:.2f} | {hour_ms:.2f}")
        else:
            count_ratio = count_ms / previous_count
            hour_ratio = hour_ms / previous_hour

            print(
                f"{n} | {count_ms:.2f} (x{count_ratio:.1f}) "
                f"| {hour_ms:.2f} (x{hour_ratio:.1f})"
            )

        previous_count = count_ms
        previous_hour = hour_ms


def main():
    """Vòng lặp menu chính."""
    logs = make_logs()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            latest_menu(logs)

        elif choice == "2":
            add_menu(logs)

        elif choice == "3":
            search_menu(logs)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
