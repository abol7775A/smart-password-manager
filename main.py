
from password_generator import generate_password
from database import PasswordDatabase
from security import create_vault, encrypt_data, decrypt_data

def main():
    print("================================")
    print("   SMART PASSWORD MANAGER")
    print("================================")

    master_password = input("Enter master password: ")

    salt, cipher = create_vault(master_password)

    database = PasswordDatabase()

    while True:
        print("""
1. Add account
2. Show accounts
3. Generate password
4. Delete account
5. Exit
""")

        choice = input("Select: ")

        if choice == "1":
            service = input("Service name: ")
            username = input("Username: ")
            password = input("Password: ")

            encrypted = encrypt_data(cipher, password)

            database.add_account(
                service,
                username,
                encrypted
            )

            print("Account saved.")

        elif choice == "2":
            accounts = database.get_accounts()

            for account in accounts:
                account_id, service, username, encrypted = account

                password = decrypt_data(cipher, encrypted)

                print(
                    f"\nID: {account_id}"
                    f"\nService: {service}"
                    f"\nUsername: {username}"
                    f"\nPassword: {password}\n"
                )

        elif choice == "3":
            print("Generated:", generate_password())

        elif choice == "4":
            account_id = int(input("Account ID: "))
            database.delete_account(account_id)
            print("Account deleted.")

        elif choice == "5":
            database.close()
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
