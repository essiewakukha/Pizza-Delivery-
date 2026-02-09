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
async def hello():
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


   

'''@auth_router.post("/signup", response_model=UserOutputModel, status_code=status.HTTP_201_CREATED)
def signup(user: SignupModel):
    # Check if email exists
    if session.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    # Check if username exists
    if session.query(User).filter(User.username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    # Create new user
    new_user = User(
        username=user.username,
        email=user.email,
        password=generate_password_hash(user.password),
        is_staff=user.is_staff,
        is_active=user.is_active
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user'''
@auth_router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(User.username == form_data.username).first()

    print("User found:", db_user)

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    password_valid = verify_password(form_data.password, db_user.password)
    print("Password valid:", password_valid)

    if not password_valid:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"message": "Login successful"}

#login route
#@auth_router.post("/login", status_code=200)
#def login(user: LoginModel, Authorize: AuthJWT = Depends(), db: Session = Depends(get_db)):
    #Find user in database
 #   db_user = db.query(User).filter(User.username == user.username).first()
  #  print("User found:", db_user)

    #  Validate username 
    # + password
    #if not db_user or not db_user.password is None:
     #   raise HTTPException(
      #      status_code=status.HTTP_401_UNAUTHORIZED,
       #     detail="Invalid username or password"
        #)
    #if not pwd_context.verify(user.password, db_user.password):
     #   raise HTTPException(
      #      status_code=status.HTTP_401_UNAUTHORIZED,
       #     detail="Invalid username or password"
        #)
    
    

    # Create tokens
    #access_token = Authorize.create_access_token(subject=user.username)
    #refresh_token = Authorize.create_refresh_token(subject=user.username)

    #  Return tokens
    #response = {
      #  "access_token": access_token,
       # "refresh_token": refresh_token
    #}
    #return jsonable_encoder(response)

    #raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
     #                   detail="invalid Username and password")
'''from fastapi import APIRouter, status, HTTPException, Depends #allows raising http exceptions
from database import SessionLocal, engine #database session and engine
from schemas import SignupModel, UserOutputModel, LoginModel#pydantic models for request and response
from models import User #SQLAlchemy User model
from passlib.context import CryptContext #for password hashing, not to store plain text passwords
from fastapi_jwt_auth import AuthJWT #for jwt authentication
from fastapi.encoders import jsonable_encoder# turns an dictionary to a json
from fastapi.exceptions import HTTPException
#creates router for auth routes
auth_router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


# create a database session
session = SessionLocal(bind=engine)

pwd_context = CryptContext(
    schemes=["bcrypt"], #password hashing scheme
    deprecated="auto"
    )

# function to hash passwords, bycrypt only uses first 72 characters
def generate_password_hash(password: str) -> str:
    return pwd_context.hash(password[:72])

#function to test route
@auth_router.get("/")
async def hello():
    return {"message": "Hello world"}



#post route for user signup, creates new user in the database and returns user data
@auth_router.post("/signup")
def signup(user: SignupModel, response_model=UserOutputModel,
           status_code=status.HTTP_201_CREATED):

    # check email
    if session.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    # check username
    if session.query(User).filter(User.username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

# create new user
    new_user = User(
        username=user.username,
        email=user.email,
        password=generate_password_hash(user.password),
        is_staff=user.is_staff,
        is_active=user.is_active
    )

    session.add(new_user)#query to add new user
    session.commit()#saving changes to db
    session.refresh(new_user)#refreshing session to get new user data

    return new_user


#create login route
@auth_router.post("/login", status_code=200)
async def login(
    user: LoginModel,
    Authorize: AuthJWT = Depends()
):
    # 1️⃣ Find user in database
    db_user = session.query(User).filter(
        User.username == user.username
    ).first()

    # 2️⃣ Validate username + password
    if not db_user or not pwd_context.verify(user.password,user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    # 3️⃣ Create tokens
    access_token = Authorize.create_access_token(
        subject=user.username
    )
    refresh_token = Authorize.create_refresh_token(
        subject=user.username
    )

    # 4️⃣ Return response
    return {
       "access_token": Authorize.create_access_token(subject=user.username),
    "refresh_token":Authorize.create_refresh_token(subject=user.username)
    }
raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
detail="invalid Username and password"'''
