import numpy as np
def create_data():
    data = np.random.uniform(0, 100, 100)
    return data

def generate_gaming_hours():
    gaming_hours = np.random.randint(0,25,100)
    return gaming_hours


def add_extreme_players(game_hours):
    game_hours = np.append(game_hours, [67, 80, 96, 100, 70])
    return game_hours




def generate_waiting_times(mean, std, amount):
    waiting_times = np.random.normal(mean,std,amount)
    waiting_times = np.clip(waiting_times, 0, None)
    return waiting_times


def generate_speedrun_times():
    speedrun_times = np.random.normal(120,20,1000)
    speedrun_times = np.clip(speedrun_times, 0, None)
    return speedrun_times



def generate_pizza_data():
    pizza_slices = np.random.randint(0, 9, 100)
    test_scores = np.random.randint(0, 101, 100)
    return pizza_slices, test_scores



def generate_pizza_data_with_relationship():
    pizza_slices = np.random.randint(0, 9, 100)

    noise = np.random.normal(0, 10, 100)

    test_scores = 50 + pizza_slices * 5 + noise
    test_scores = np.clip(test_scores, 0, 100)

    return pizza_slices, test_scores


def generate_comparison_data():
    dataset_1 = np.array([4, 4, 4, 4, 5, 5, 5, 6, 6, 7,])
    dataset_2 = np.array([1, 1, 1, 1, 5, 5, 9, 9, 9, 9,])

    return dataset_1, dataset_2