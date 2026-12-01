# import time
# import asyncio

# async def fact(n):
#     print("Начал факториал", time.strftime('%X'))
#     r = 1
#     for i in range(1, n + 1):
#         await asyncio.sleep(0.1)
#         r *= i
#     print("Закончил факториал", time.strftime("%X"))
#     return i

# async def fib(n):
#     print("Начал Фибоначчи", time.strftime("%X"))
#     a = 0
#     b = 1
#     r = 1
#     for i in range(2, n + 1):
#         await asyncio.sleep(0.1)
#         r = a + b
#         a = b
#         b = r
#     print("Закончил Фибоначчи", time.strftime("%X"))
#     return r

# async def main():
#     n = 10
#     fast_task = asyncio.create_task(fact(n))
#     fib_task = asyncio.create_task(fib(n))
#     print("Факториал", await fast_task)
#     print("Число Фибоначчи", await fib_task)

# asyncio.run(main())


# import time
# import asyncio

# async def empty():
#     pass

# async def fact(n):
#     print("Начал факториал", time.strftime('%X'))
#     r = 1
#     for i in range(1, n + 1):
#         taskempty = asyncio.create_task(empty())
#         await taskempty
#         r *= i
#     print("Закончил факториал", time.strftime("%X"))
#     return i

# async def fib(n):
#     print("Начал Фибоначчи", time.strftime("%X"))
#     a = 0
#     b = 1
#     r = 1
#     for i in range(2, n + 1):
#         taskempty = asyncio.create_task(empty())
#         await taskempty
#         r = a + b
#         a = b
#         b = r
#     print("Закончил Фибоначчи", time.strftime("%X"))
#     return r

# async def main():
#     n = 10
#     fast_task = asyncio.create_task(fact(n))
#     fib_task = asyncio.create_task(fib(n))
#     print("Факториал", await fast_task)
#     print("Число Фибоначчи", await fib_task)

# asyncio.run(main())


# import time
# import asyncio

# async def empty():
#     pass

# async def fact(n):
#     print("Начал факториал", n, time.strftime('%X'))
#     if n == 1:
#         return 1
#     else:
#         task1 = asyncio.create_task(fact(n - 1))
#         return n * (await task1)

# async def fib(n):
#     print("Начал Фибоначчи", n, time.strftime("%X"))
#     if n <= 2:
#         return 1
#     else:
#         task1 = asyncio.create_task(fib(n - 1))
#         task2 = asyncio.create_task(fib(n - 2))
#         return (await task1) + (await task2)

# async def main():
#     n = 10
#     fast_task = asyncio.create_task(fact(n))
#     fib_task = asyncio.create_task(fib(n))
#     print("Факториал", await fast_task)
#     print("Число Фибоначчи", await fib_task)

# asyncio.run(main())


# import numpy as np

# def square(M):
#     L = M.flat
#     if set(L) == [0]:
#         return 1
#     else:
#         return max(square(M[1:, 1:]),
#                    square(M[1:, :-1]),
#                    square(M[:-1, 1:]),
#                    square(M[:-1, :-1]))

# M = [[0, 1, 0, 1, 1],
#      [0, 1, 0, 0, 0],
#      [1, 1, 0, 0, 0],
#      [0, 0, 0, 0, 0],
#      [0, 0, 1, 0, 1]]

# M = np.array(M)
# print(square(M))


# class hlist:
#     def __hash__(self):
#         return sum(self[i] * i ** 2 for i in range(len(self)))

# D = {hlist([0, 1, 0]) : "a", hlist([1, 0, 1]) : "b", hlist([1, 1, 1]) : "c"}
# print(D)


from numpy import array 

class matrix:
    def __init__(self, arr):
        self.arr = self.arr(arr)

    def __str__(self):
        return str(self.arr)

    def __getitem__(self, ind):
        return self.arr[ind]

    def __hash__(self):
        f = self.arr.flat
        return sum(int(f[i]) * i ** 2 for i in range(len(f)))


M = [[0, 1, 0, 1, 1],
     [0, 1, 0, 0, 0],
     [1, 1, 0, 0, 0],
     [0, 0, 0, 0, 0],
     [0, 0, 1, 0, 1]]

M = matrix(M)
print(M)
print(hash(M))
