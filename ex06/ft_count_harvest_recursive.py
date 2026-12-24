def ft_count(n):
    if n > 1:
        ft_count(n - 1)
    print(f"Day {n}")


def ft_count_harvest_recursive():
    n = int(input("Days until harvest: "))
    ft_count(n)
    print("Harvest time!")
