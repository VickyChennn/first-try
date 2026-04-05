import random


def main() -> None:
    numbers = [random.uniform(0, 100) for _ in range(10)]
    average = sum(numbers) / len(numbers)
    print(f"10个随机数: {numbers}")
    print(f"10个随机数的平均值: {average}")


if __name__ == "__main__":
    main()
