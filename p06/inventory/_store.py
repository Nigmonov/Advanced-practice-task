class Inventory:
    def __init__(self, free: dict[str, int]):
        self._free = dict(free)

    def take(self, room_type: str) -> bool:
        if self._free.get(room_type, 0) < 1:
            return False
        self._free[room_type] -= 1
        return True
