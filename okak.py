from src.utils.auth import AuthManager

auth = AuthManager()
hashed = auth.hash_password("admin123")
print(hashed)