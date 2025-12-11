import bcrypt
from pathlib import Path

# Configuration
USER_DATA_FILE = Path("users.txt")


class AuthenticationManager:
    """Manages user authentication and registration"""

    def __init__(self, user_file: Path = USER_DATA_FILE):
        self.user_file = user_file

    def _generate_hash(self, plaintext_password: str) -> bytes:
        """Generate bcrypt hash from password"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(plaintext_password.encode("utf-8"), salt)

    def _check_password_match(self, plaintext_password: str, hashed_password: bytes) -> bool:
        """Verify password against stored hash"""
        return bcrypt.checkpw(plaintext_password.encode("utf-8"), hashed_password)

    def _username_exists(self, username: str) -> bool:
        """Check if username already exists in file"""
        if not self.user_file.exists():
            return False

        with open(self.user_file, "r") as file:
            for record in file:
                stored_user = record.strip().split(":")[0]
                if stored_user == username:
                    return True
        return False

    def register_new_user(self, username: str, password: str, role: str) -> bool:
        """Register a new user account"""
        if self._username_exists(username):
            return False

        password_hash = self._generate_hash(password).decode("utf-8")

        with open(self.user_file, "a") as file:
            file.write(f"{username}:{password_hash}:{role}\n")

        return True

    def verify_credentials(self, username: str, password: str) -> tuple:
        """Validate user credentials and return authentication status"""
        if not self.user_file.exists():
            return (False, None)

        with open(self.user_file, "r") as file:
            for record in file:
                components = record.strip().split(":")

                if len(components) != 3:
                    continue

                stored_user, stored_hash, stored_role = components

                if stored_user == username:
                    password_valid = self._check_password_match(
                        password,
                        stored_hash.encode("utf-8")
                    )

                    if password_valid:
                        return (True, stored_role)
                    else:
                        return (False, None)

        return (False, None)


# These are the functions that will be imported
def create_account(username: str, password: str, role: str) -> bool:
    """Create a new user account"""
    auth_manager = AuthenticationManager()
    return auth_manager.register_new_user(username, password, role)


def authenticate(username: str, password: str) -> tuple:
    """Authenticate user and return (success, role)"""
    auth_manager = AuthenticationManager()
    return auth_manager.verify_credentials(username, password)