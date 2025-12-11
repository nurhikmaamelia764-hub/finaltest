# Stack Single
stack = []

# Push (menambah)
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack setelah push:", stack)

# Pop (menghapus elemen paling atas)
stack.pop()

print("Stack setelah pop:", stack)

# Melihat elemen teratas
print("Top:", stack[-1])
# Stack Double
size = 10
data = [None] * size

top1 = -1            # Stack 1 bergerak dari kiri → kanan
top2 = size          # Stack 2 bergerak dari kanan → kiri

# Push ke stack 1
def push1(value):
    global top1, top2
    if top1 + 1 == top2:
        print("Stack 1 penuh!")
    else:
        top1 += 1
        data[top1] = value

# Push ke stack 2
def push2(value):
    global top1, top2
    if top2 - 1 == top1:
        print("Stack 2 penuh!")
    else:
        top2 -= 1
        data[top2] = value

# Pop dari stack 1
def pop1():
    global top1
    if top1 == -1:
        print("Stack 1 kosong!")
    else:
        top1 -= 1

# Pop dari stack 2
def pop2():
    global top2
    if top2 == size:
        print("Stack 2 kosong!")
    else:
        top2 += 1


# Contoh penggunaan
push1(10)
push1(20)
push2(99)
push2(88)

print("Isi array:", data)

pop1()
pop2()

print("Isi array setelah pop:", data)
