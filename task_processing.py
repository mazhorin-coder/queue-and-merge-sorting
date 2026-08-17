from my_queue import Queue

def task_processing(tasks):
    queue = Queue()
    
    for task in tasks:
        queue.enqueue(task)
        
    current_time = 0

    while not queue.is_empty():
        task = queue.dequeue()
        task_name = task['name']
        duration = task['duration']
        
        current_time += duration
        print(f"Задача '{task_name}' успешно завершена. Текущее время выполнения: {current_time} сек.")

tasks_list = [
    {"name": "Загрузка изображения", "duration": 4},
    {"name": "Применение фильтра", "duration": 2},
    {"name": "Оптимизация размера", "duration": 1},
    {"name": "Экспорт в галерею", "duration": 3}
]
    
task_processing(tasks_list)
