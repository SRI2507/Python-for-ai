try:
    with open("dense.txt", "r") as f:
       content = f.read()
       number = int(content)
       data = 10 / number
    print("Done")
except FileNotFoundError:
    print("Content is over")
except ValueError:
    print("enter a valid number not zero")
except TypeError:
    print("enter a number")
except Exception as e:
    print(f"Content Error:{e}")
    raise
else:
    print("enter a valid values and check the code")
finally:
    if 'dense' in locals() and not f:
        print("dense file will be created")
    print("file should be present in the specific path")
