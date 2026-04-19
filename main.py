def write_note():
    try:
        message = input("Enter a short note/message: ")
        with open("notes.txt", "w") as file:
            file.write(message + "\n")
        print("Message saved successfully.\n")
    except Exception as e:
        print("Error:", e)


def read_note():
    try:
        with open("notes.txt", "r") as file:
            print("\n--- File Content ---")
            print(file.read())
    except FileNotFoundError:
        print("File not found.")


def append_note():
    try:
        new_message = input("\nEnter another note: ")
        with open("notes.txt", "a") as file:
            file.write(new_message + "\n")

        print("\n--- Updated Content ---")
        with open("notes.txt", "r") as file:
            print(file.read())
    except Exception as e:
        print("Error:", e)


# Run program
write_note()
read_note()
append_note()