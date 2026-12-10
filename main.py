from data import create_data, generate_gaming_hours, add_extreme_players, generate_waiting_times, generate_running_times
from diagram import show_histogram, show_gaming_hours_histogram, show_waiting_times_histogram
from statistics import analyze_prices, analyze_gaming_hours, analyze_waiting_times, analyze_percentiles
data_list = create_data()
print("Antal värden i resultatet:", len(data_list))
print("Första 10 värdena i data_list:", data_list[:10])

show_histogram(data_list)


bikes_prices = [3200, 2000, 1700, 1300, 6000]

mean_price, median_price = analyze_prices(bikes_prices)

print("Medelpris:", mean_price)
print("Medianpris:", median_price)

gaming_hours = generate_gaming_hours()

print("Speltimmar för 100 personer:", gaming_hours)

average, middle, most_common = analyze_gaming_hours(gaming_hours)

print("Medelvärde speltimmar:", average)
print("Median speltimmar:", middle)
print("Typvärde speltimmar:", most_common)


show_gaming_hours_histogram(gaming_hours)


gaming_hours_with_extremes = add_extreme_players(gaming_hours)

average, middle, most_common = analyze_gaming_hours(gaming_hours_with_extremes)

print("--- Efter att extrema spelare har lagts till ---")
print("Antal personer:", len(gaming_hours_with_extremes))
print("Medelvärde speltimmar:", average)
print("Median speltimmar:", middle)
print("Typvärde speltimmar:", most_common)



waiting_times_1 = generate_waiting_times(12, 2, 200)
waiting_times_2 = generate_waiting_times(12, 5, 200)

show_waiting_times_histogram(waiting_times_1, "Kö 1 - Väntetider")
show_waiting_times_histogram(waiting_times_2, "Kö 2 - Väntetider")


average, middle, standard_deviation = analyze_waiting_times(waiting_times_1)
print("Medelvärde väntetider (Kö 1):", average)
print("Median väntetider (Kö 1):", middle)
print("Standardavvikelse väntetider (Kö 1):", standard_deviation)


running_times = generate_running_times()
percentiles = analyze_percentiles(running_times)

percentile_levels = [10, 25, 50, 75, 90]

print("Percentiler för 1 km löptider:")

for i in range(len(percentiles)):
    print(percentile_levels[i], "percentilen:", round(percentiles[i], 1), "sekunder")

