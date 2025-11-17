
from typing import Callable

def funcallback(x:int, y:str, callback: Callable[[str],None]) -> None:
    for i in range(x):
        print(f"Iteration {i+1}: {y}")
        callback(y+" processed in iteration "+str(i+1))
    print("All iterations completed.")

def  callbackLogic(message:str) -> None:
    print(f"Callback received message: {message}")

def  callbackLogic2(message:str) -> None:
    print(f"Another callback received message: {message.upper()}")

funcallback(3,"Dofun",callbackLogic)
funcallback(5,"Test",callbackLogic2)
funcallback(2,"Hello",lambda msg: print(f"Lambda callback received: {msg[::-1]}"))  # Using a lambda function as callback