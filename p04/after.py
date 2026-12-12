from enum import Enum

class RoomType(Enum):
    STANDARD = 100
    LUXE = 180

VIP_PERCENT = 10

def stay_price(room_type: RoomType, nights: int, is_vip: bool) -> int:
    if nights < 1:
        raise ValueError("Kamida bir kecha")
    total = room_type.value * nights
    return total * (100 - VIP_PERCENT) // 100 if is_vip else total
