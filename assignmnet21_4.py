import threading

def Sum(data):

    total = 0

    for i in data:
        total = total + i

    print("Sum =", total)


def Product(data):

    product = 1

    for i in data:
        product = product * i

    print("Product =", product)


n = int(input("Enter number of elements: "))

data = []

for i in range(n):
    data.append(int(input("Enter element: ")))

t1 = threading.Thread(target=Sum, args=(data,))
t2 = threading.Thread(target=Product, args=(data,))

t1.start()
t2.start()

t1.join()
t2.join()