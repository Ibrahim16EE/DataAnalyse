import numpy as np
def create_data():
    data = np.random.uniform(0, 100, 100)
    return data

def generate_gaming_hours():
    gaming_hours = np.random.randint(0,25,100)
    return gaming_hours