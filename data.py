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


def generate_running_times():
    running_times = np.random.normal(300,45,1000)
    running_times = np.clip(running_times, 0, None)
    return running_times