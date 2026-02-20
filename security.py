from jose import jwt
from passlib.context import CryptContext

SECRET_KEY="ChuckNorris2026"
ALGORITHM="HS256"

pwd_context=CryptContext(schemes=["bcrypt"])

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(password,hash):
    return pwd_context.verify(password,hash)

def create_token(user):
    return jwt.encode({"sub":user},SECRET_KEY,algorithm=ALGORITHM)

def decode_token(token):
    return jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])["sub"]