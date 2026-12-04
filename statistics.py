import numpy as np

def analyze_prices(prices):
    average = np.mean(prices)
    middle = np.median(prices)

    return average, middle

from collections import Counter

def analyze_gaming_hours(hours):
    average = np.mean(hours)
    middle = np.median(hours)
    most_common = Counter(hours).most_common(1)[0][0]

    return average, middle, most_common


