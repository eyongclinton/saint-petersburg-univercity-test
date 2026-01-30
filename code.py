import re
import unittest

def is_palindrome(text: str) -> bool:
    """
    Проверяет, является ли строка палиндромом.
    
    Функция игнорирует регистр символов, пробелы и знаки препинания.
    
    Args:
        text (str): Входная строка для проверки.
        
    Returns:
        bool: True, если строка палиндром, иначе False.
    """
    # Очистка строки: оставляем только буквы и цифры, приводим к нижнему регистру
    # Используем регулярное выражение для фильтрации символов
    clean_text = "".join(re.findall(r'[a-zA-Zа-яА-Я0-9]+', text)).lower()
    
    # Сравнение строки с её перевернутой копией
    return clean_text == clean_text[::-1]

class TestPalindrome(unittest.TestCase):
    """
    Класс для проведения Unit-тестов функции is_palindrome.
    """

    def test_example_from_task(self):
        """Тест примера из задания (Я иду с мечем судия)"""
        # "яидусмечемсудия" читается одинаково в обе стороны
        self.assertTrue(is_palindrome("Я иду с мечем судия"))

    def test_russian_palindromes(self):
        """Тесты классических русских палиндромов"""
        self.assertTrue(is_palindrome("А роза упала на лапу Азора"))
        self.assertTrue(is_palindrome("Аргентина манит черного"))

    def test_punctuation_and_case(self):
        """Проверка игнорирования знаков препинания и регистра"""
        self.assertTrue(is_palindrome("Madam, I'm Adam!"))
        self.assertFalse(is_palindrome("Это не палиндром"))

    def test_empty_string(self):
        """Проверка пустой строки"""
        self.assertTrue(is_palindrome(""))

if __name__ == "__main__":
    # Запуск тестов
    unittest.main()
