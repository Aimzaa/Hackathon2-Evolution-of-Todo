"""
Authentication Helper for handling JWT tokens
"""
import os
import jwt
from typing import Optional, Dict, Any
from datetime import datetime


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verify JWT token and return user information
    """
    try:
        # Get secret from environment
        secret = os.getenv("JWT_SECRET")
        if not secret:
            # Fallback - in production, this should be set in environment
            secret = "dev_secret_key_for_testing"

        # Decode the token
        payload = jwt.decode(token, secret, algorithms=["HS256"])

        # Verify that the token hasn't expired
        exp = payload.get("exp")
        if exp and datetime.utcfromtimestamp(exp) < datetime.utcnow():
            return None  # Token expired

        return payload
    except jwt.ExpiredSignatureError:
        return None  # Token expired
    except jwt.InvalidTokenError:
        return None  # Invalid token
    except Exception:
        return None  # Other error


def extract_user_id_from_token(token: str) -> Optional[int]:
    """
    Extract user ID from JWT token
    """
    payload = verify_token(token)
    if payload:
        # Common JWT claims for user ID
        return payload.get("sub") or payload.get("user_id") or payload.get("id")
    return None


def validate_user_token(token: str) -> bool:
    """
    Validate if a user token is valid
    """
    return verify_token(token) is not None


def get_user_info_from_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Get user information from token
    """
    payload = verify_token(token)
    if payload:
        # Extract common user information from JWT
        user_info = {
            "user_id": payload.get("sub") or payload.get("user_id") or payload.get("id"),
            "email": payload.get("email"),
            "username": payload.get("username"),
            "exp": payload.get("exp"),
            "iat": payload.get("iat")
        }
        return {k: v for k, v in user_info.items() if v is not None}  # Remove None values
    return None