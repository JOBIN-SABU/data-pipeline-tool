import matplotlib.pyplot as plt

class TrainingVisualizer:
    def __init__(self):
        self.metrics = {}

    def log(self, **kwargs):
        for key, value in kwargs.items():
            if key not in self.metrics:
                self.metrics[key] = []
            self.metrics[key].append(value)

    def plot(self):
        for key, values in self.metrics.items():
            plt.plot(values, label=key)

        plt.xlabel("Step")
        plt.ylabel("Value")
        plt.legend()
        plt.show()

    def reset(self):
        self.metrics = {}