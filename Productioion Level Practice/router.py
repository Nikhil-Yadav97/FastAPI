from fastapi import APIRouter

router = APIRouter()

@router.post(
    "/users",
    response_model=UserResponse,
    status_code=201
)
async def create_user(
    user: UserCreate
):

    result = await user_service.create_user(user)

    return result