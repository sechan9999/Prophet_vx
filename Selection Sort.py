# Selection Sort
def SelectionSort(A):
    n = len(A)
    for i in range(n):
        minIndex = i
        for j in range(i + 1, n):
            if A[j] < A[minIndex]:  # 불필요한 'j != minIndex' 조건 제거
                minIndex = j
        A[i], A[minIndex] = A[minIndex], A[i]  # 올바른 swap 수행

# Test
import random

num_failed = 0
total_tests = 100

for test_num in range(total_tests):
    length = random.randint(2, 50)
    lst = [random.randint(0, 100) for _ in range(length)]
    SelectionSort(lst)

    # Check if list has been sorted
    for k in range(len(lst) - 1):
        if lst[k] > lst[k + 1]:  # 오름차순 정렬 확인
            num_failed += 1
            print(f"Test #{test_num + 1}: List is not sorted")
            break  # 한 번만 출력하고 테스트 종료

    if num_failed > 0:
        break  # 첫 번째 실패가 발생하면 중단

if num_failed > 0:
    print("\nFailed")
else:
    print(f"Passed {total_tests}/{total_tests} tests")


#insertion sort
def insertion_sort(arr):
    for i in range(1, len(arr)):  
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:  
            arr[j + 1] = arr[j]  
            j -= 1
        arr[j + 1] = key  

# 테스트 코드
arr = [5, 3, 8, 4, 2]
insertion_sort(arr)
print("삽입 정렬 결과:", arr)

#selection sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):  
            if arr[j] < arr[min_idx]:  
                min_idx = j  
        arr[i], arr[min_idx] = arr[min_idx], arr[i]  

# 테스트 코드
arr = [5, 3, 8, 4, 2]
selection_sort(arr)
print("선택 정렬 결과:", arr)

