from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

#hash password using bcrypt
def hash(password: str):
    return pwd_context.hash(password[:72])

def verify(plain_password: str, hashed_password):
    return pwd_context.verify(plain_password, hashed_password) 