# s = 0
# for i in range(1, 10, 2):
#     s += i

# print(s)


# s = sum(i for i in range(1, 10, 2))
# print(s)


# s = sum(range(1, 10, 2))
# print(s)


# st = 1
# q = 2
# fin = 100
# s = 0
# while st < fin:
#     s += st
#     st *= 2

# print(s)


# def geom(st, q, fin):
#     L = []
#     while st < fin:
#         L.append(st)
#         st *= q
#     return L


# print(sum(el for el in geom(1, 2, 100)))


# def f(x):
#     return x ** 2, x ** 3, x ** 4

# print(f(5))


# def f(x):
#     yield x ** 2
#     yield x ** 3
#     yield x ** 4

# print(f(5))
# for el in f(5):
#     print(el)


# def f(x):
#     yield x ** 2
#     yield x ** 3
#     yield x ** 4

# gen = f(5)
# print(next(gen))
# print(next(gen))
# print(next(gen))


# def geom(st, q, fin):
#     while True:
#         yield st
#         st *= q

# p = geom(1, 2, 100)
# print(next(p))
# print(next(p))
# print(next(p))
# print(next(p))
# print(next(p))
# print(next(p))
# print(next(p))


# def range(st, fin, q, f = lambda st, q: st + q):
#     while st < fin:
#         yield st
#         st = f(st, q)

# print(sum(range(1, 10, 2)))
# print(sum(range(1, 100, 2, lambda st, q: st * q)))


# def range(*args):
#     if len(args) == 1:
#         st = 0
#         fin = args[0]
#         q = 1
#         f = lambda st, q: st + q
#     elif len(args) == 2:
#         st = args[0]
#         fin = args[1]
#         q = 1
#         f = lambda st, q: st + q
#     elif len(args) == 3:
#         st = args[0]
#         fin = args[1]
#         q = args[2]
#         f = lambda st, q: st + q
#     elif len(args) == 4:
#         st = args[0]
#         fin = args[1]
#         q = args[2]
#         f = args[3]
#     else:
#         st = args[0]
#         fin = args[1]
#         q = args[2]
#         f = args[3]
#     while st < fin:
#         yield st
#         st = f(st, q)
    

# print(sum(range(10)))
# print(sum(range(5, 10)))
# print(sum(range(2, 10, 2)))
# print(sum(range(1, 100, 2, lambda st, q: st * q)))


# def averager():
#     s = 0
#     c = 0
#     def avg(a):
#         nonlocal s
#         nonlocal c
#         s += a
#         c += 1
#         return s / c
#     return avg


# A = averager()
# B = averager()
# print(A(10))
# print(B(1))
# print(A(20))
# print(B(2))
# print(A(30))
# print(B(3))
# print(A(40))
# print(B(4))


# def averager():
#     def __init__(self):
#         self.s = 0
#         self.c = 0
#     def __call__(self, a):
#         self.s += a
#         self.c += 1
#         return self.s / self.c


# A = averager()
# B = averager()
# print(A(10))
# print(B(1))
# print(A(20))
# print(B(2))
# print(A(30))
# print(B(3))
# print(A(40))
# print(B(4))


# def f():
#     x = yield
#     res = x ** 2
#     y = yield
#     res += x * y + y
#     return res

# A = f()
# B = f()
# next(A)
# next(B)
# A.send(2)
# B.send(20)
# print(A.send(3))
# print(B.send(30))


def coroutine(f):
    def wrapper():
        res = f()
        next(res)
        return res
    return wrapper

@coroutine
def f():
    x = yield
    res = x ** 2
    y = yield
    res += x * y + y

A = f()
B = f()
next(A)
next(B)
A.send(2)
B.send(20)
print(A.send(3))
print(B.send(30))