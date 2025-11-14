import pandas as pd
import numpy as np

print("Le carnet fonctionne !")

def signal_scalping(prices):
    if len(prices) < 3:
        return "WAIT"

    if prices[-1] > prices[-2] > prices[-3]:
        return "BUY"
    elif prices[-1] < prices[-2] < prices[-3]:
        return "SELL"
    else:
        return "WAIT"

test_prices = [100, 100.2, 100.5]
print("Signal :", signal_scalping(test_prices))
