def max_subarray(numbers):
    """Return (maximum_sum, start_index, end_index) for a contiguous subarray.

    Indices are zero-based and the end index is inclusive. If several
    subarrays have the same maximum sum, the first one is returned.
    """
    if not numbers:
        raise ValueError("Массив не должен быть пустым")

    current_sum = numbers[0]
    maximum_sum = numbers[0]
    current_start = 0
    best_start = 0
    best_end = 0

    for index in range(1, len(numbers)):
        # Start a new segment only when the previous sum is negative.
        if current_sum < 0:
            current_sum = numbers[index]
            current_start = index
        else:
            current_sum += numbers[index]

        if current_sum > maximum_sum:
            maximum_sum = current_sum
            best_start = current_start
            best_end = index

    return maximum_sum, best_start, best_end


def main():
    raw = input("Введите целые числа через пробел: ").strip()
    if not raw:
        print("Ошибка: массив не должен быть пустым.")
        return

    try:
        numbers = [int(value) for value in raw.split()]
    except ValueError:
        print("Ошибка: вводите только целые числа, разделённые пробелами.")
        return

    total, start, end = max_subarray(numbers)
    print(f"Максимальная сумма: {total}")
    print(f"Подмассив: {numbers[start:end + 1]}")
    print(f"Индексы начала и конца: с {start} по {end}")


if __name__ == "__main__":
    main()
