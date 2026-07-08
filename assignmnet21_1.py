import threading

def ChkPrime(no):
    if no <= 1:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False

    return True


def Prime(data):
    print("Prime Numbers:")
    for i in data:
        if ChkPrime(i):
            print(i)


def NonPrime(data):
    print("Non-Prime Numbers:")
    for i in data:
        if not ChkPrime(i):
            print(i)


n = int(input("Enter number of elements: "))

data = []

for i in range(n):
    data.append(int(input("Enter element: ")))

t1 = threading.Thread(target=Prime, args=(data,), name="Prime")
t2 = threading.Thread(target=NonPrime, args=(data,), name="NonPrime")

t1.start()
t2.start()

t1.join()
t2.join()