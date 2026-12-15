# This file is: work/async.py
# The comments below explain the purpose of each section or statement.
# Import a module or a specific name needed by this file.
import asyncio

# async def fetch_data(delay):
#     print("fetching data...")
#     await asyncio.sleep(delay)
#     print("data fetched")
#     return {"data":"some data"}

# async def main():
#     print("start of main coroutine")
#     task = fetch_data(2)
    
#     print("end of main coroutine")
#     result = await task
#     print(f"received result:{result}")
   
# asyncio.run(main())

# Execute this statement as part of the surrounding logic.
async def fetch_data(id,sleep_time):
    # Display the value or message to the console.
    print(f"Coroutine {id} starting to fetch data")
    # Execute this statement as part of the surrounding logic.
    await asyncio.sleep(sleep_time)
    # Return the resulting value and exit this function.
    return {"id":id, "data": f"Sample data from coroutine {id}"}

# Execute this statement as part of the surrounding logic.
async def main():
    # task1 = asyncio.create_task(fetch_data(1,2))
    # task2 = asyncio.create_task(fetch_data(2,3))
    # task3 = asyncio.create_task(fetch_data(3,1))

    # result1 = await task1
    # result2 = await task2
    # result3 = await task3

    # print(result1,result2,result3)
    # Assign or update the value stored in results.
    results  = await asyncio.gather(fetch_data(1,2),fetch_data(2,1),fetch_data(3,3))

    # Repeat the following block for each value produced by the iterable.
    for result in results:
        # Display the value or message to the console.
        print(f"received result:{result}")

# Execute this statement as part of the surrounding logic.
asyncio.run(main())
