import hashlib
import math


class BloomFilter:
    def __init__(self, size=1000, hash_count=3):
        self.size = size
        self.hash_count = hash_count
        self.bit_array = [0] * size

    def _hashes(self, item):
        results = []
        for i in range(self.hash_count):
            hash_obj = hashlib.md5((item + str(i)).encode('utf-8'))
            digest = int(hash_obj.hexdigest(), 16)
            results.append(digest % self.size)
        return results

    def add(self, item):
        for idx in self._hashes(item):
            self.bit_array[idx] = 1

    def check(self, item):
        return all(self.bit_array[idx] == 1 for idx in self._hashes(item))


def check_password_uniqueness(bloom, passwords):
    result = {}

    for pwd in passwords:
        if pwd is None or not isinstance(pwd, str) or pwd.strip() == "":
            result[pwd] = "некоректний пароль"
        elif bloom.check(pwd):
            result[pwd] = "вже використаний"
        else:
            result[pwd] = "унікальний"

    return result


if __name__ == "__main__":
    # создаём Bloom Filter
    bloom = BloomFilter(size=1000, hash_count=3)

    # уже использованные пароли
    existing_passwords = ["12345", "qwerty", "admin"]

    for pwd in existing_passwords:
        bloom.add(pwd)

    # новые пароли для проверки
    test_passwords = ["12345", "newpass", "", None, "admin", "hello123"]

    result = check_password_uniqueness(bloom, test_passwords)

    for password, status in result.items():
        print(f"{password} -> {status}")