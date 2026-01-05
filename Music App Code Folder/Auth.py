import time

class Auth:
    def __init__(self):
        self.correct_username = "user123"
        self.correct_password = "Givemetheykey123"
        self.failed_attempts = 0
        self.locked_until = None

    # Authenticate user credentials
    def authenticate(self) -> bool:
        while True:
            # Check if account is locked
            if self.locked_until and time.time() < self.locked_until:
                remaining = int(self.locked_until - time.time())
                print(f"Account locked. Try again in {remaining} seconds.")
                time.sleep(min(remaining, 5))
                continue
            username = input("Username: ")
            password = input("Password: ")
            # Validate credentials
            if username == self.correct_username and password == self.correct_password:
                self.failed_attempts = 0
                return True
            else:
                # Increment failed attempts
                self.failed_attempts += 1
                print("Invalid credentials. Please try again.")
                if self.failed_attempts >= 3:
                    print("Too many failed attempts. Account locked for 5 minutes.")
                    self.locked_until = time.time() + 300
                    self.failed_attempts = 0
        return False
