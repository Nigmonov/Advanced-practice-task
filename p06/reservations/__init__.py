def reserve(inventory, guest: str, room_type: str) -> str:
    if not inventory.take(room_type):
        raise ValueError("Bo'sh xona yo'q")
    return f"{guest}:{room_type}"
