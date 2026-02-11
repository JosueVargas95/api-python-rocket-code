from fastapi import Request
from secure import Secure

secure_headers = Secure()

async def set_secure_headers(request: Request, call_next):
    response = await call_next(request)
    secure_headers.set_headers(response)
    return response