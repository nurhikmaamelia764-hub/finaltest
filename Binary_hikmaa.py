def binary_search(data, x):
    left = 0
    right = len(data) - 1

    while left <= right:
        mid = (left + right) // 2

        if data[mid] == x:
            return mid
        elif data[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Contoh penggunaan
arr = [2, 5, 8, 12, 19, 25, 30]
cari = 19
hasil = binary_search(arr, cari)

print("Binary Search:", "Ditemukan di index", hasil if hasil != -1 else "Tidak ditemukan")
def interpolation_search(data, x):
    low = 0
    high = len(data) - 1

    while low <= high and x >= data[low] and x <= data[high]:

        # Rumus posisi perkiraan
        pos = low + ((x - data[low]) * (high - low)) // (data[high] - data[low])

        if data[pos] == x:
            return pos
        elif data[pos] < x:
            low = pos + 1
        else:
            high = pos - 1

    return -1


# Contoh penggunaan
arr = [2, 4, 6, 8, 10, 12, 14]
cari = 10
hasil = interpolation_search(arr, cari)

print("Interpolation Search:", "Ditemukan di index", hasil if hasil != -1 else "Tidak ditemukan")
