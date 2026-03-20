
import numpy as np

def run_simulation(results):
    return {
        "avg_wait": np.mean(results),
        "std_wait": np.std(results)
    }
