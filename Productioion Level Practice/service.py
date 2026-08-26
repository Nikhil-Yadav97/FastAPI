class UserService:

    def __init__(self, repository):
        self.repository = repository

    async def create_user(self, user_data):

        existing = await self.repository.find_by_email(
            user_data.email
        )

        if existing:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

        return await self.repository.create(
            user_data.model_dump()
        )