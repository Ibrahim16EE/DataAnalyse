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


def analyze_waiting_times(waiting_times):
    average = np.mean(waiting_times)
    middle = np.median(waiting_times)
    standard_deviation = np.std(waiting_times)

    return average, middle, standard_deviation


def analyze_percentiles(times):
    percentiles = np.percentile(times, [10, 25, 50, 75, 90])
    return percentiles


def analyze_comparison_data(data):
    average = np.mean(data)
    middle = np.median(data)
    standard_deviation = np.std(data)

    return average, middle, standard_deviation