
class Process:

    def __init__(self, pid, max_need, allocation):

        self.pid = pid
        self.max_need = max_need
        self.allocation = allocation

        self.need = []
        self.state = "Ready"

        self.calculate_need()

    def calculate_need(self):

        self.need = []

        for i in range(len(self.max_need)):
            remaining = self.max_need[i] - self.allocation[i]
            self.need.append(remaining)
