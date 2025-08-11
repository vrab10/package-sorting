from typing import Union

def sort(width: Union[int, float],
         height: Union[int, float],
         length: Union[int, float],
         mass: Union[int, float]) -> str:
    dims = (width, height, length)
    if any(d < 0 for d in dims) or mass < 0:
        raise ValueError("Dimensions and mass must be non-negative numbers.")
    volume = width * height * length
    is_bulky = volume >= 1_000_000 or any(d >= 150 for d in dims)
    is_heavy = mass >= 20
    return "REJECTED" if (is_bulky and is_heavy) else ("SPECIAL" if (is_bulky or is_heavy) else "STANDARD")
