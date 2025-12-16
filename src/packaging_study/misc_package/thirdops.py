def third_func() -> None:
    print("Hello from third_func!")
    import sys
    print("-"*60)
    print("sys.path")
    for path in sys.path:
        print(f"  {path}")
    print("-"*60)
    print("sys.executable")
    print(f"  {sys.executable}")
    print("-"*60)
    import os
    print("-"*60)
    print("os.getcwd()")
    print(f"  {os.getcwd()}")
    print(f"os file path: {os.__file__}")
    print("-"*60)