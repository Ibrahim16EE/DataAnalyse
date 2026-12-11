import matplotlib.pyplot as plt

def show_histogram(data):
    plt.hist(data, bins=10)
    plt.title("Fördelning av slumpmässiga värden")
    plt.xlabel("Värde")
    plt.ylabel("Antal")
    plt.show()


def show_gaming_hours_histogram(gaming_hours):
    plt.hist(gaming_hours, bins=10)
    plt.title("Fördelning av speltimmar per vecka")
    plt.xlabel("Timmar per vecka")
    plt.ylabel("Antal personer")
    plt.show()



def show_waiting_times_histogram(data, title):
    plt.hist(data, bins=15)
    plt.title(title)
    plt.xlabel("Väntetid (minuter)")
    plt.ylabel("Antal personer")
    plt.show()




def show_scatter_plot(x, y, title):
    plt.scatter(x, y)
    plt.title(title)
    plt.xlabel("Antal pizzabitar")
    plt.ylabel("Provpoang")
    plt.show()