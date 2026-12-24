"""Базовый модуль расчёта тоннажа тренировки для веб-приложения FitLog."""

def calc_tonnage(sets):
    return sum(weight * reps for weight, reps in sets)

if __name__ == "__main__":
    sample_sets = [(70, 8), (70, 8), (72.5, 6), (72.5, 6)]
    print(f"Общий тоннаж: {calc_tonnage(sample_sets)} кг")
