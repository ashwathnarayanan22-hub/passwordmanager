
import getpass

from pathlib import Path
from cryptography.fernet import InvalidToken

from storage import create_vault, load_vault, save_vault


VAULT_EXISTS = Path(__file__).resolve().parent / "data" / "vault.json"


def authenticate():

    if not VAULT_EXISTS.exists():

        print("\nCreate your master password")

        master_password = getpass.getpass("Master password: ")

        if len(master_password) < 8:
            print("Password must contain at least 8 characters.")
            return None

        confirm_password = getpass.getpass("Confirm password: ")

        if master_password != confirm_password:
            print("Passwords do not match.")
            return None

        salt, credentials = create_vault(master_password)

        print("\nVault created successfully!")

        return master_password, salt, credentials

    else:

        print("\nEnter your master password")

        master_password = getpass.getpass("Master password: ")

        try:
            salt, credentials = load_vault(master_password)

            print("\nLogin successful!")

            return master_password, salt, credentials

        except InvalidToken:
            print("\nIncorrect master password!")
            return None

        except (ValueError, KeyError, TypeError):
            print("\nVault data is invalid or corrupted.")
            return None


def add_password(credentials, master_password, salt):

    website = input("Website/App name: ").strip()

    if not website:
        print("Website name cannot be empty.")
        return

    username = input("Username/Email: ").strip()

    password = getpass.getpass("Password to save: ")

    credentials[website] = {
        "username": username,
        "password": password
    }

    save_vault(credentials, master_password, salt)

    print("\nCredentials saved successfully!")


def view_passwords(credentials):

    if not credentials:
        print("\nNo passwords saved yet.")
        return

    print("\nSaved websites:")

    for website in credentials:
        print("-", website)


def get_password(credentials):

    website = input("Enter website name: ").strip()

    if website in credentials:

        print("\nWebsite:", website)
        print("Username:", credentials[website]["username"])
        print("Password:", credentials[website]["password"])

    else:
        print("\nWebsite not found!")


def delete_password(credentials, master_password, salt):

    website = input("Enter website name to delete: ").strip()

    if website in credentials:

        confirmation = input(
            "Are you sure you want to delete? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":

            del credentials[website]

            save_vault(credentials, master_password, salt)

            print("\nCredentials deleted successfully!")

        else:
            print("\nDeletion cancelled.")

    else:
        print("\nWebsite not found!")


def main():

    result = authenticate()

    if result is None:
        return

    master_password, salt, credentials = result

    while True:

        print("\n========== PASSWORD MANAGER ==========")

        print("1. Add Password")
        print("2. View Saved Websites")
        print("3. Get Password")
        print("4. Delete Password")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            add_password(credentials, master_password, salt)

        elif choice == "2":

            view_passwords(credentials)

        elif choice == "3":

            get_password(credentials)

        elif choice == "4":

            delete_password(credentials, master_password, salt)

        elif choice == "5":

            print("\nThank you for using Password Manager!")

            break

        else:

            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
