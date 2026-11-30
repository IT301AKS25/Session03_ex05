"""Nghiệp vụ nhật ký quẹt thẻ Viettel Tower."""

import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475],
    ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720],
    ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    return [
        [f"VT{1000 + k % 500}", k * 1440 // n]
        for k in range(n)
    ]


def to_text(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi HH:MM thành số phút từ 00:00."""
    text = text.strip()

    try:
        # Kiểm tra đúng định dạng HH:MM
        if len(text) != 5 or text[2] != ":":
            raise ValueError

        hour = int(text[:2])
        minute = int(text[3:])

        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            raise ValueError

        return hour * 60 + minute

    except ValueError:
        raise ValueError(
            "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
        )


def latest(logs, k):
    """Lấy k lượt gần nhất, mới nhất trước."""
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")

    return [log[:] for log in logs[-k:][::-1]]


def add_swipe(logs, card, time_text):
    """Kiểm tra và ghi lượt quẹt mới."""
    card = card.strip().upper()

    # Kiểm tra mã thẻ
    if (
        len(card) != 6
        or card[:2] != "VT"
        or not card[2:].isdigit()
    ):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    # Kiểm tra giờ
    minute = parse_time(time_text)

    # Kiểm tra giờ không được lùi
    if logs and minute < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})"
        )

    new_log = [card, minute]
    logs.append(new_log)

    return new_log


def count_card(logs, card):
    """Đếm số lượt quẹt của một thẻ."""
    card = card.strip().upper()

    count = 0

    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count


def busiest_hour(logs):
    """Tìm giờ đông nhất bằng 24 bộ đếm."""
    if not logs:
        return (None, 0)

    counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    max_count = max(counts)
    busiest = counts.index(max_count)

    return (busiest, max_count)


def benchmark(sizes, number=10):
    """Đo thời gian thực hiện hai thao tác tra cứu."""
    results = []

    for n in sizes:
        logs = make_big_logs(n)

        # Đo thời gian đếm lượt một thẻ
        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        )

        # Đo thời gian tìm giờ đông nhất
        busiest_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=number
        )

        # Đổi sang ms cho một lần gọi
        count_ms = count_time / number * 1000
        busiest_ms = busiest_time / number * 1000

        results.append((n, count_ms, busiest_ms))

    return results
