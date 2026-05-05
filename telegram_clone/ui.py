from services import login_user,register_user
from utils import Response



def menu():
    print("""
        Login       => 1
        Register    => 2
        Logout      => 3 
        Add contact => 4
        Create Chat => 5
        Exit        => q
    """)
    return input("...")



def run():
    while True:
        choice = menu()
        if choice == '1':
            username = input("Enter your username : ")
            password = input("Enter your password : ")
            response : Response = login_user(username,password)
            print(response)

        elif choice == '2':
            username = input("Enter your username : ")
            password = input("Enter your password : ")

            response: Response = register_user(username, password)
            print(response)

        elif choice == 'q':
            break



if __name__ == "__main__":
    run()