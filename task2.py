from collections import deque

def is_palindrome(text):
    """
    Перевіряє, чи є рядок паліндромом, ігноруючи регістр та пробіли.
    Використовує deque для порівняння символів з обох кінців.
    """
    # Нормалізація рядка: переведення в нижній регістр та видалення пробілів
    processed_text = text.lower().replace(" ", "")
    
    # Створення двосторонньої черги з символів рядка
    char_deque = deque(processed_text)
    
    # Порівняння символів з обох кінців
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
            
    return True

if __name__ == "__main__":
    # Тестові приклади для перевірки
    test_strings = [
        "A man a plan a canal Panama",  # Паліндром
        "No lemon no melon",            # Паліндром
        "Hello World",                  # Не паліндром
        "Madam",                        # Паліндром
        "Step on no pets",              # Паліндром
        "12321",                        # Паліндром (числа як рядки)
        "12345"                         # Не паліндром
    ]
    
    print("Результати перевірки на паліндром:")
    for s in test_strings:
        result = is_palindrome(s)
        status = "Паліндром" if result else "Не паліндром"
        print(f"'{s}': {status}")
