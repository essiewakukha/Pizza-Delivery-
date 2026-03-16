from ast import Return
from fastapi import APIRouter, status, HTTPException, Depends
from database import SessionLocal, engine
from schemas import SignupModel, UserOutputModel,LoginModel
from models import User
from passlib.context import CryptContext
from fastapi_jwt_auth import AuthJWT
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import HTTPException
from database import get_db
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
def verify_password(plain_password, hashed_password):
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.verify(plain_password, hashed_password)


auth_router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

# DB session
session = SessionLocal(bind=engine)

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def generate_password_hash(password: str) -> str:
    return pwd_context.hash(password[:72])


@auth_router.get("/")
async def hello(Authorize: AuthJWT = Depends()):

    try:
        Authorize.jwt_required()
    except Exception as e:
        raise HTTPException(status_code=401, detail="invalid token")
    return {"message": "Hello world"}

@auth_router.post("/signup", response_model=UserOutputModel, status_code=201)
def signup(user: SignupModel, db: Session = Depends(get_db)):
    # check email
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    # check username
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    # create user
    new_user = User(
        username=user.username,
        email=user.email,
        password=pwd_context.hash(user.password[:72]),  # hash password
        is_staff=user.is_staff,
        is_active=user.is_active
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user  #  FastAPI will serialize this via UserOutputModel


   


@auth_router.post("/login", status_code=200)
def login(
    user: LoginModel,
    db: Session = Depends(get_db),
    Authorize: AuthJWT = Depends() 
):
    db_user = db.query(User).filter(User.username == form_data.username).first()

    print("User found:", db_user)

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    password_valid = verify_password(form_data.password, db_user.password)
    print("Password valid:", password_valid)

    if not password_valid:
        raise HTTPException(status_code=401, detail="Invalid credentials")

     #create tokens 
     # Create tokens
    access_token = Authorize.create_access_token(subject=str(db_user.username))
    refresh_token = Authorize.create_refresh_token(subject=str(db_user.username))

    #Return tokens
    response = {
        "access_token": access_token, 
        "refresh_token": refresh_token
    }
    return response
    return {"message": "Login successful"} 

#refreshing tokens
@auth_router.get( "/refresh")
async def refresh_token(Authorize: AuthJWT = Depends()):
    try:
        Authorize.jwt_refresh_token_required()
    except Exception as e:
        raise HTTPException(status_code=401, detail="please provide a valid refresh token")
    
    current_user = Authorize.get_jwt_identity()
    access_token = Authorize.create_access_token(subject=current_user)
    return jsonable_encoder({"access_token": access_token})