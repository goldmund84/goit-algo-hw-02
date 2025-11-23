import queue
import time
import random

# Створити чергу заявок
request_queue = queue.Queue()
request_id_counter = 0

def generate_request():
    """
    Генерує нову заявку та додає її до черги.
    """
    global request_id_counter
    request_id_counter += 1
    request = f"Заявка-{request_id_counter}"
    request_queue.put(request)
    print(f"Згенерована та додана заявка: {request}")

def process_request():
    """
    Обробляє заявку з черги, якщо вона не пуста.
    """
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Обробка заявки: {request}")
        # Симулюємо час обробки
        time.sleep(random.uniform(0.1, 0.5))
        request_queue.task_done()
    else:
        print("Черга заявок пуста.")

def main():
    """
    Головна функція для запуску симуляції обробки заявок.
    """
    print("Початок симуляції обробки заявок (Press Ctrl+C to stop)...")
    try:
        while True:
            # Симулюємо нові заявки
            if random.random() < 0.7:  # 70% шанс на генерацію нової заявки
                generate_request()
            
            process_request()
            
            # Маленька затримка для відображення симуляції
            time.sleep(0.2)
    except KeyboardInterrupt:
        print("\nСимуляція обробки заявок завершена.")

if __name__ == "__main__":
    main()
