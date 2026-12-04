import Ibrahim_Musa


def main():
    print("Welcome to professor assistant version 1.0")
    # Enter the Name
    name = input("Please Enter Your Name: ")
    if name == "Ibrahim Musa" or name == "ibrahim musa":
        Ibrahim_Musa.main()
    else:
        print("Access denied. Professor not recognized.")


if __name__ == "__main__":
    main()