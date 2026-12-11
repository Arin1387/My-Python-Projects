from database import create_database
from gui import start_gui


# This function starts the Student Management System.
def main():

    create_database()
    start_gui()


if __name__ == "__main__":
    main()