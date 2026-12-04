from data import create_data
from diagram import show_histogram
from statistics import analyze_prices
from data import generate_gaming_hours
from statistics import analyze_gaming_hours
from diagram import show_gaming_hours_histogram
from data import create_data, generate_gaming_hours, add_extreme_players
data_list = create_data()
print ("Hur många värden finns det i resultatet", len(data_list))
print("Första 10 värdena i resultatet:", data_list[:10])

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


extreme_hours = generate_extreme_hours()
gaming_hours_with_extremes = np.concatenate((gaming_hours, extreme_hours))