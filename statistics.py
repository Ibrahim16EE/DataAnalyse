import numpy as np

def analyze_prices(prices):
    average = np.mean(prices)
    middle = np.median(prices)

    return average, middle