from fastapi import HTTPException

def admin_only(role: str):
    if role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can perform this action"
        )