from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from . import schemas, database, models
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

#SECRET_KEY
SECRET_KEY = settings.secret_key

#ALGORITHM
ALGORITHM = settings.algorithm


#EXPIRATION TIME OF THE TOKEN
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes

# here the data is the payload
def create_access_token(data: dict):
    to_encode = data.copy() #copy the data, dont want to change the original data
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    # payload contains: user_id and expiration time
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM) # need to pass the payload, secret key and the algorithm

    return encoded_jwt


def verify_access_token(token: str, credentials_exception):

    try: 
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)

        id = payload.get("user_id")

        if id is None:
            raise credentials_exception

        token_data = schemas.TokenData(id=id)

    except JWTError:
        raise credentials_exception

    # the token_data for now is only returing the id
    return token_data

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    credentials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})

    user_token = verify_access_token(token, credentials_exception)
    user = db.query(models.User).filter(user_token.id == models.User.id).first()

    return user