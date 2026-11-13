from data import create_data
from diagram import show_histogram

data_list = [5,5,5,5,5]

print ("Hur många värden finns det i resultatet", len(data_list))
print("Första 10 värdena i resultatet:", data_list[:10])

show_histogram(data_list)