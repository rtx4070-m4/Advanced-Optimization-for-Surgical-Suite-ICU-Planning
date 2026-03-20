
import pandas as pd
import numpy as np

def generate_data(n=50, seed=42):
    np.random.seed(seed)

    data = []
    for i in range(n):
        surgery_type = np.random.choice(["elective", "emergency"], p=[0.7, 0.3])

        duration = np.random.lognormal(mean=2.5, sigma=0.4)
        icu_stay = np.random.gamma(shape=2, scale=1.5)

        data.append({
            "patient_id": i,
            "type": surgery_type,
            "duration": duration,
            "icu_stay": icu_stay,
            "surgeon_id": np.random.randint(1, 6)
        })

    df = pd.DataFrame(data)
    df.to_csv("data/sample_dataset.csv", index=False)
    return df

if __name__ == "__main__":
    generate_data()
