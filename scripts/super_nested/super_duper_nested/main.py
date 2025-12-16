def main():
    print("Hello from packaging-study!")
    print("-"*60)
    import sys
    print(f"sys.path: {sys.path}")
    print("-"*60)
    print(__package__)
    print("-"*60)

    from packaging_study.calc_package import add, subtract, multiply, divide
    from packaging_study.misc_package import other_func, third_func
    print(add(1, 2))
    print(subtract(1, 2))
    print(multiply(1, 2))
    print(divide(1, 2))

    other_func()

    third_func()

if __name__ == "__main__":
    main()
