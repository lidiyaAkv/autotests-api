import time
import asyncio


def fetch_data():
    print("Fetching data...")
    time.sleep(2)


# for _ in range(5):
#     fetch_data()


async def fetch_data_async(task_num):
    print("Fetching data...")
    print(f"--> [Корутина {task_num}] НАЧАЛА ВЫПОЛНЯТЬСЯ!")
    await asyncio.sleep(2)
    print(f"<-- [Корутина {task_num}] ЗАВЕРШИЛАСЬ!")


loop = asyncio.new_event_loop()
print("1. Сейчас будем создавать задачи (create_task)...")
tasks = [
    loop.create_task(fetch_data_async(1)),
    loop.create_task(fetch_data_async(2)),
    loop.create_task(fetch_data_async(3)),
    loop.create_task(fetch_data_async(4)),
    loop.create_task(fetch_data_async(5))
]
print("2. Задачи созданы! Обратите внимание: ни одна корутина еще не запустилась.")
print("3. А вот теперь запускаем сам цикл событий (run_until_complete)...")
loop.run_until_complete(asyncio.wait(tasks))
loop.close()
