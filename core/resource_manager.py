
class ResourceManager:

    def __init__(self):
        self.processes = []
        self.resources = []

    def add_process(self, process):
        self.processes.append(process)

    def add_resource(self, resource):
        self.resources.append(resource)

    def calculate_available(self):

        total_resources = [
            resource.total for resource in self.resources
        ]

        allocated_resources = [0] * len(self.resources)

        for process in self.processes:

            if len(process.allocation) != len(self.resources):
                raise ValueError(
                    "Process allocation does not match resources"
                )

            for i in range(len(self.resources)):
                allocated_resources[i] += process.allocation[i]

        available = []

        for i in range(len(self.resources)):

            remaining = (
                total_resources[i] - allocated_resources[i]
            )

            if remaining < 0:
                raise ValueError("Resource allocation exceeds total")

            available.append(remaining)

            self.resources[i].available = remaining

        return available

    def get_bankers_data(self):

        available = self.calculate_available()

        allocation = [
            process.allocation for process in self.processes
        ]

        max_need = [
            process.max_need for process in self.processes
        ]

        need = [
            process.need for process in self.processes
        ]

        return {
            "available": available,
            "allocation": allocation,
            "max_need": max_need,
            "need": need
        }
