from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError

from app.utils.jwt import SECRET_KEY, ALGORITHM

# 🔐 token extraction from header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# ✅ STEP 1: VERIFY TOKEN (USER LOGIN CHECK)
def verify_token(token: str = Depends(oauth2_scheme)):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # 🔴 safety check (IMPORTANT)
        if not payload:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token expired or invalid"
        )


# ✅ STEP 2: ADMIN CHECK
def admin_required(user_data: dict = Depends(verify_token)):

    role = user_data.get("role")

    if role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return user_data


# (OPTIONAL) USER CHECK
def user_required(user_data: dict = Depends(verify_token)):

    role = user_data.get("role")

    if role not in ["user", "admin"]:
        raise HTTPException(
            status_code=403,
            detail="User access required"
        )

    return user_data