from fastapi import Depends, HTTPException, Header
from typing import Optional


def get_current_user(authorization: Optional[str] = Header(None)):
    """
    Simple authentication for testing purposes.
    In production, use JWT, OAuth2, etc.

    Token format: "Bearer company_id:user_id"
    Examples:
    - "Bearer 1:100" -> User 100 from Company 1
    - "Bearer 2:200" -> User 200 from Company 2
    """
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")

    token = authorization.replace("Bearer ", "")

    # Parse token (format: company_id:user_id)
    try:
        parts = token.split(":")
        if len(parts) != 2:
            raise ValueError("Invalid token format")

        company_id = int(parts[0])
        user_id = int(parts[1])

        return {
            "user_id": user_id,
            "company_id": company_id,  # This will be used for multi-tenant filtering
            "username": f"user_{user_id}",
        }
    except (ValueError, IndexError):
        raise HTTPException(
            status_code=401,
            detail="Invalid token format. Use: Bearer company_id:user_id"
        )


def optional_auth(authorization: Optional[str] = Header(None)):
    """Optional authentication for testing endpoints without strict auth"""
    if not authorization:
        return None
    return get_current_user(authorization)
