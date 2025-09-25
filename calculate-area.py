def area(length, width):    
    return length * width

def perimeter(length, width):
    return length * 2 + width * 2

def volume(length, width, height):
    return length * width * height

def surfaceArea(length, width, height):
    return ((length * width) + (length * height) + (width * height)) * 2

try:
    assert area(10, -5) == 100
except AssertionError as e:
    print(e, "Positive numbers only")
assert area(0, 9999) == 0
assert perimeter(10, 10) == 40
assert volume(10, 10, 10) == 1000
assert volume(9999, 0, 9999) == 0
assert surfaceArea(10, 10, 10) == 600
assert surfaceArea(5, 8, 10) == 340