def index_of_k(arr, k) -> int:
    # Add your code here
    for i in range(len(arr)):
        if arr[i] == k:
            return i + 1
    return -1

# Phần nhập dữ liệu và in kết quả
arr = list(map(int, input().split()))
k = int(input())
print(index_of_k(arr, k))
      

