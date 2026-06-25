import asyncio


async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")
    return "Result 1"


async def task2():
    print("Task 2 started")
    await asyncio.sleep(3)
    print("Task 2 completed")
    return "Result 2"


async def task3():
    print("Both tasks completed! Now running Task 3")


async def main():
    result1, result2 = await asyncio.gather(task1(), task2())
    print("Results:", result1, result2)
    await task3()


if __name__ == "__main__":
    print(123)
    asyncio.run(main())
