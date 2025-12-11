import asyncio

async def birinci_fonksiyon():
    print("birinci fonksiyon başladı")
    await asyncio.sleep(5)
    print("biirnci fonksiyon sonlandi")
    return 5

async def ikinci_fonksiyon():
    print("ikinci fonksiyon başladı")
    await asyncio.sleep(5)
    print("ikinci fonksiyon sonlandi")
    return 10

async def main():

    task1 = asyncio.create_task(birinci_fonksiyon())
    task2 = asyncio.create_task(ikinci_fonksiyon())

    x= await task1
    y= await task2

    print(x)
    print(y)


if __name__ == '__main__':
    asyncio.run((main())) # maini boyle calıstırıyoruz