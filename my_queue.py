from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Попытка удалить элемент из пустой очереди")
        return self.queue.popleft()

    def is_empty(self):
        return len(self.queue) == 0

    def peek(self):
        if self.is_empty():
            return None
        return self.queue[0]

if __name__ == "__main__":
    q = Queue()
    print(f"Проверка, пуста ли очередь: {q.is_empty()}")
    q.enqueue(1)
    q.enqueue(2)
    print(f"Первый элемент: {q.peek()}")
    print(f"Удален элемент: {q.dequeue()}")
    print(f"Первый элемент после удаления: {q.peek()}")
