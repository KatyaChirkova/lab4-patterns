from abc import ABC, abstractmethod

class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, array):
        pass

class BubbleSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Sorting using Bubble Sort")
        n = len(array)
        for i in range(n):
            for j in range(0, n - i - 1):
                if array[j] > array[j + 1]:
                    array[j], array[j + 1] = array[j + 1], array[j]
        return array

class QuickSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Sorting using Quick Sort")
        return self._quick_sort(array)
    
    def _quick_sort(self, array):
        if len(array) <= 1:
            return array
        pivot = array[len(array) // 2]
        left = [x for x in array if x < pivot]
        middle = [x for x in array if x == pivot]
        right = [x for x in array if x > pivot]
        return self._quick_sort(left) + middle + self._quick_sort(right)

class SelectionSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Sorting using Selection Sort")
        n = len(array)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if array[j] < array[min_idx]:
                    min_idx = j
            array[i], array[min_idx] = array[min_idx], array[i]
        return array

class Sorter:
    def __init__(self):
        self.strategy = None
    
    def set_strategy(self, strategy: SortingStrategy):
        self.strategy = strategy
    
    def sort_array(self, array):
        if not self.strategy:
            raise ValueError("Sorting strategy not set")
        return self.strategy.sort(array.copy())

# Пример использования
if __name__ == "__main__":
    sorter = Sorter()
    
    array1 = [5, 3, 8, 4, 2]
    print(f"Original array: {array1}")
    
    # Использование стратегии сортировки пузырьком
    sorter.set_strategy(BubbleSortStrategy())
    result1 = sorter.sort_array(array1)
    print(f"Sorted: {result1}\n")
    
    # Использование стратегии быстрой сортировки
    sorter.set_strategy(QuickSortStrategy())
    result2 = sorter.sort_array(array1)
    print(f"Sorted: {result2}\n")
    
    # Использование стратегии сортировки выбором
    sorter.set_strategy(SelectionSortStrategy())
    result3 = sorter.sort_array(array1)
    print(f"Sorted: {result3}")
