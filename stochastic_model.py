
import numpy as np

def generate_scenarios(df, n_scenarios=10):
    scenarios = []
    for _ in range(n_scenarios):
        noisy = df.copy()
        noisy["duration"] *= np.random.normal(1, 0.1, size=len(df))
        scenarios.append(noisy)
    return scenarios
