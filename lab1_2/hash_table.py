class HashTable:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size

    def hash(self, key):
        A = 0.6180339887
        return int(self.size * ((key * A) % 1))

    def insert(self, triangle):
        key = triangle.area()
        idx = self.hash(key)
        for i in range(self.size):
            j = (idx + i) % self.size
            if self.data[j] is None:
                self.data[j] = triangle
                return True
        return False

    def delete_by_perimeter_greater(self, p):
        keep = []
        for v in self.data:
            if v is not None and v.perimeter() <= p:
                keep.append(v)
        self.data = [None] * self.size
        for t in keep:
            self.insert(t)

    def __repr__(self):
        return "\n".join(
            str(i) + ": " + (str(v) if v else "---")
            for i, v in enumerate(self.data)
        )
