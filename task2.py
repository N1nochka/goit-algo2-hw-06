import re
import time
import sys
from datasketch import HyperLogLog

# Регулярний вираз для IPv4
IP_PATTERN = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'


def exact_count(filename):
    """Точний підрахунок унікальних IP (set). Повертає кількість або None у разі помилки."""
    unique_ips = set()
    try:
        with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                match = re.search(IP_PATTERN, line)
                if match:
                    unique_ips.add(match.group())
        return len(unique_ips)
    except FileNotFoundError:
        print(f"❌ Помилка: файл '{filename}' не знайдено.")
        return None
    except Exception as e:
        print(f"❌ Помилка при читанні файлу: {e}")
        return None


def hll_count(filename):
    """Наближений підрахунок унікальних IP (HyperLogLog). Повертає кількість або None у разі помилки."""
    hll = HyperLogLog(p=14)
    try:
        with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                match = re.search(IP_PATTERN, line)
                if match:
                    hll.add(match.group().encode('utf-8'))
        return len(hll)
    except FileNotFoundError:
        print(f"❌ Помилка: файл '{filename}' не знайдено.")
        return None
    except Exception as e:
        print(f"❌ Помилка при читанні файлу: {e}")
        return None


def benchmark(filename):
    """Порівняння точного та наближеного підрахунку."""
    print(f"\n📂 Обробка файлу: {filename}")

    # Точний підрахунок
    start = time.time()
    exact = exact_count(filename)
    if exact is None:
        return  # якщо помилка – виходимо
    t_exact = time.time() - start

    # HyperLogLog
    start = time.time()
    approx = hll_count(filename)
    if approx is None:
        return
    t_hll = time.time() - start

    # Похибка (уникаємо ділення на нуль)
    error = abs(exact - approx) / exact * 100 if exact else 0

    # Таблиця результатів
    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТИ ПОРІВНЯННЯ")
    print("=" * 60)
    print(f"{'Метод':<30}{'Унікальні IP':<20}{'Час (сек.)'}")
    print("-" * 60)
    print(f"{'Точний підрахунок (set)':<30}{exact:<20}{t_exact:.4f}")
    print(f"{'HyperLogLog':<30}{approx:<20}{t_hll:.4f}")
    print(f"{'Похибка (%)':<30}{error:.2f}")
    print("=" * 60)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("⚠️  Використання: python task2.py <шлях_до_лог_файлу>")
        print("   Наприклад: python task2.py lms-stage-access.log")
        sys.exit(1)
    else:
        benchmark(sys.argv[1])