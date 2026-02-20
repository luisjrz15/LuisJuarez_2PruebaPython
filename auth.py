from fastapi import APIRouter,Depends,HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from security import *

router=APIRouter()

fake_user={
"username":"admin",
"password_hash":hash_password("1234")
}

@router.post("/login")
def login(form:OAuth2PasswordRequestForm=Depends()):
    if form.username!=fake_user["username"]:
        raise HTTPException(status_code=401)

    if not verify_password(form.password,fake_user["password_hash"]):
        raise HTTPException(status_code=401)

    token=create_token(form.username)
    return {"access_token":token,"token_type":"bearer"}