import time

class SearchCache:
    """Cache-aside: TTL va bron bo'lganda tozalash."""
    def __init__(self, load, ttl=30, clock=time.monotonic):
        self.load, self.ttl, self.clock, self.data = load, ttl, clock, {}

    def search(self, key):
        hit = self.data.get(key)
        if hit and hit[0] > self.clock():
            return hit[1]
        value = self.load(key)
        self.data[key] = (self.clock() + self.ttl, value)
        return value

    def invalidate(self):
        self.data.clear()
