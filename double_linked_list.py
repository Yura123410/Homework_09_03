from itertools import count


class Node:
    def __init__(self, data, next_node=None, prev_node=None):
        self.data = data
        self.next_node = next_node
        self.prev_node = prev_node


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head  # работа с текущей головой
            self.head.prev_node = new_node  # работа с текущей головой
        self.head = new_node
        print(f"Теперь в голове узел с данными {self.head.data}")

    def insert_at_tail(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node
            new_node.prev_node = self.tail
        self.tail = new_node
        print(f"Теперь в хвосте узел с данными {self.tail.data}")

    def remove_from_head(self):
        if not self.head:
            print("Список пуст")
            return None
        removed_node = self.head
        self.head = self.head.next_node
        if self.head:
            self.head.prev_node = None
        else:
            self.tail = None
        print(f"Были удалены данные {removed_node.data} из головы списка.")
        if self.head:
            print(f"Теперь голова списка {self.head.data}")
        else:
            print("Список теперь пуст")
        return removed_node.data

    def remove_from_tail(self):
        if self.tail is None:
            return None
        removed_node = self.tail
        self.tail = self.tail.prev_node
        if self.tail:
            self.tail.next_node = None
        else:
            self.head = None
        print(f"Были удалены данные {removed_node.data} из хвоста списка.")
        if self.tail:
            print(f"Теперь хвост списка {self.tail.data}")
        return removed_node.data

    def print_ll_from_head(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_node
        print("Список выведен с начала")

class AdvancedLinkedList(LinkedList):
    def print_ll_from_head(self):
        """Печать списка в обратном порядке от хвоста к голове"""
        current_node = self.tail
        while current_node is not  None:
            print(current_node.data)
            current_node = current_node.prev_node
        print("Список выведен с конца")

    def insert_at_index(self, data, index):
        """Добавление элемента по указанному индексу"""
        if index < 0:
            raise  ValueError("Ошибка!Индекс не может быть отрицательным")

        if index == 0:
            self.insert_at_head(data)
            return

        current = self.head
        current_index = 0

        while current is not None and current_index < index - 1:
            current = current.next_node
            current_index += 1

        if current is None:
            self.insert_at_tail(data)
        else:
            new_node = Node(data)
            new_node.next_node = current.next_node
            new_node.prev_node = current

            if current.next_node:
                current.next_node.prev_node = new_node
            else:
                self.tail = new_node

            current.next_node = new_node

    def remove_from_index(self, index):
        """Удаление элемента, по указанному индексу"""
        if index == 0:
            return self.remove_from_head()

        current = self.head
        current_index = 0

        while current is not None and current_index < index:
            current = current.next_node
            current_index += 1

        if current is None:
            print(f"Элемент с индексом {index} не найден")
            return None

        if current.prev_node:
            current.prev_node.next_node = current.next_node
        if current.next_node:
            current.next_node.prev_node = current.prev_node
        else:
            self.tail = current.prev_node

        print(f"Элемент {current.data} удален с позиции {index}")
        return current.data

    def remove_node_by_data(self, data):
        """Удаление элемента по данным узла"""
        current = self.head

        while current is not None:
            if current.data == data:
                if current.prev_node:
                    current.prev_node.next_node = current.next_node
                else:
                    self.head = current.next_node

                if current.next_node:
                    current.next_node.prev_node = current.prev_node
                else:
                    self.tail = current.prev_node

                print(f"Элемент {data} удален")
                return True
            current = current.next_node

        print(f"Элемент {data} не найден")
        return False

    def len_ll(self):
        """Узнаем длину связанного списка"""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next_node
        return count

    def contains_from_head(self, data):
        """Проверка на содержание элемента с головы списка"""
        current = self.head
        index = 0
        while current is not None:
            if current.data == data:
                print(f"Элемент {data} найден на позиции {index}")
                return True
            current = current.next_node
            index += 1
        print(f"Элемент {data} НЕ найден")
        return False

    def contains_from_tail(self, data):
        """Проверка на содержание элемента с конца списка"""
        current = self.tail
        index = self.len_ll() - 1
        while current is not None:
            if current.data == data:
                print(f"Элемент {data} найден на позиции {index}")
                return True
            current = current.prev_node
            index -= 1
        print(f"Элемент {data} НЕ найден")
        return False

    def contains_from(self, data, from_head=True):
        """Проверка по выбору с начала или с хвоста"""
        if from_head:
            return self.contains_from_head(data)
        else:
            return self.contains_from_tail(data)

def main():

    ll = AdvancedLinkedList()

    print("Добавление в голову")
    ll.insert_at_head(3)
    ll.insert_at_head(2)
    ll.insert_at_head(1)

    print("Добавление в конец")
    ll.insert_at_tail(4)
    ll.insert_at_tail(5)

    print("Добавление по индексу")
    ll.insert_at_index(25, 2)
    ll.print_ll_from_head()

    print("Удаление по индексу")
    ll.remove_from_index(2)
    ll.print_ll_from_head()

    print("Удаление по значению")
    ll.remove_node_by_data(4)
    ll.print_ll_from_head()

    print("Поиск элемента")
    ll.contains_from_head(3)
    ll.contains_from_tail(2)

    print(f"Длинна списка: {ll.len_ll()}")

    print("Удаление из головы и с хвоста")
    ll.remove_from_head()
    ll.print_ll_from_head()

    ll.remove_from_tail()
    ll.print_ll_from_head()

if __name__ == '__main__':
    main()








