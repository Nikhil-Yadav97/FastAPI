import asyncio
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()


async def get_user():
    await asyncio.sleep(1)

    return {
        "id": 1,
        "name": "Nikhil"
    }


async def get_posts():
    await asyncio.sleep(1)

    return [
        "Post 1",
        "Post 2"
    ]


async def get_followers():
    await asyncio.sleep(1)

    return [
        "Rahul",
        "Aman"
    ]


def send_notification(user_id: int):
    print(f"Notification sent to {user_id}")


@app.get("/dashboard")
async def dashboard():

    user, posts, followers = await asyncio.gather(
        get_user(),
        get_posts(),
        get_followers()
    )

    return {
        "user": user,
        "posts": posts,
        "followers": followers
    }


@app.post("/notify")
async def notify(
    background_tasks: BackgroundTasks
):

    
    # function and positonal argument is passed to background task
    background_tasks.add_task(
        send_notification,
        1
    )

    return {
        "message": "Notification scheduled"
    }