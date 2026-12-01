# Bài thực hành 03 - Câu 04
# Truy cập phần tử đầu tiên và cuối cùng trong một Tuple.

chuoi = input("Nhập các phần tử của tuple (cách nhau bởi dấu cách hoặc dấu phẩy): ")
my_tuple = tuple(chuoi.replace(",", " ").split())

print("Tuple:", my_tuple)

if len(my_tuple) == 0:
    print("Tuple rỗng, không có phần tử đầu và cuối!")
else:
    print("Phần tử đầu tiên:", my_tuple[0])
    print("Phần tử cuối cùng:", my_tuple[-1])
