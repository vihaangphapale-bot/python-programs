def sort(a, b):
    if a < b:
        return b, a
    else:
        return a, b

def ava(a, b):
    return (a+b)//2

hl = input("Think of a number, I'll try to guess it. for each guess i give tell me if your number is higher, lower, or the number you thought of. Let's start. 50(Type h or l). ")
m1 = 0
m2 = 50
if hl == "h":
    m1 = 100
elif hl == "l":
    m1 = 0
else:
    print("I guessed your number.")
    q = True
q = False
while not q:
    m2, m1 = sort(m1, m2)
    a = ava(m1, m2)
    hl = input(str(a) + ": ")
    if hl == "h":
        m1 = a
    elif hl == "l":
        m2 = a
    else:
        print("I guessed your number.")
        q = True