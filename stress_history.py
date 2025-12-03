class StressHistory:
    def __init__(self, ax):
        self.history = []
        self.line, = ax.plot([], [], color="cyan", linewidth=2)
        self.ax = ax

    def update(self, value):
        self.history.append(value)
        if len(self.history) > 50:
            self.history.pop(0)
        self.line.set_data(range(len(self.history)), self.history)
        self.ax.set_xlim(0, 50)
        self.ax.set_ylim(0, 100)
