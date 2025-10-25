import math

def circumference_from_radius(radius):
    return 2 * math.pi * radius

def circumference_from_diameter(diameter):
    return math.pi * diameter

def main():
    mode = input("Calculate from (r)adius or (d)iameter? [r/d]: ").strip().lower()
    if mode == 'd':
        d = float(input("Enter diameter: "))
        c = circumference_from_diameter(d)
        print(f"Circumference (from diameter {d}): {c:.4f}")
    else:
        r = float(input("Enter radius: "))
        c = circumference_from_radius(r)
        print(f"Circumference (from radius {r}): {c:.4f}")

if __name__ == '__main__':
    main()
