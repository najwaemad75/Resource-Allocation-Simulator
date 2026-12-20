
class Resource:

    def __init__(self, rid, total):

        self.rid = rid
        self.total = total
        self.available = total

    def allocate(self, amount):

        if amount <= self.available:
            self.available -= amount
            return True

        return False

    def release(self, amount):

        self.available += amount
