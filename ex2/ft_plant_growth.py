#!/opt/pyenv/shims/python3
class Plant:
    def __init__(self, name: str, height: float, ages: int) -> None:
        self.name = name
        self.height = height
        self.ages = ages

    def age(self, days: int) -> None:
        for _ in range(days):
            self.ages += 1
            self.grow()

    def grow(self) -> None:
        self.height += 0.8

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.ages} days old")

def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    growth = 0.0
    rose.show()
    for i in range (1, 8):
        rose.age(1)
        print(f"=== Day {i} ===")
        rose.show()
        growth += 0.8
    print(f"Growth this week: {round(growth, 1)}cm")

if __name__ == '__main__':
    main()
