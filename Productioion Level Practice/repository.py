class UserRepository:

    async def create(self, user):
        result = await db.users.insert_one(user)

        return {
            "id": str(result.inserted_id),
            **user
        }

    async def find_by_id(self, user_id):
        return await db.users.find_one({
            "_id": user_id
        })