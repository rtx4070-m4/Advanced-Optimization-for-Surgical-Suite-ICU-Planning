
import matplotlib.pyplot as plt

def plot_results(values):
    plt.hist(values)
    plt.title("Wait Time Distribution")
    plt.savefig("results/plots/wait_times.png")
