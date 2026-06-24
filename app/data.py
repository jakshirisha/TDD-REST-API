"""Seed data generator for JSONPlaceholder-style resources."""

POSTS_COUNT = 100
COMMENTS_COUNT = 500
ALBUMS_COUNT = 100
PHOTOS_COUNT = 5000
TODOS_COUNT = 200
USERS_COUNT = 10


def _posts():
    return [
        {
            "id": i,
            "userId": ((i - 1) % USERS_COUNT) + 1,
            "title": f"Post title {i}",
            "body": f"Post body content for item {i}.",
        }
        for i in range(1, POSTS_COUNT + 1)
    ]


def _comments():
    return [
        {
            "id": i,
            "postId": ((i - 1) % POSTS_COUNT) + 1,
            "name": f"Commenter {i}",
            "email": f"user{i}@example.com",
            "body": f"Comment body {i}.",
        }
        for i in range(1, COMMENTS_COUNT + 1)
    ]


def _albums():
    return [
        {
            "id": i,
            "userId": ((i - 1) % USERS_COUNT) + 1,
            "title": f"Album {i}",
        }
        for i in range(1, ALBUMS_COUNT + 1)
    ]


def _photos():
    return [
        {
            "id": i,
            "albumId": ((i - 1) % ALBUMS_COUNT) + 1,
            "title": f"Photo {i}",
            "url": f"https://picsum.photos/id/{i % 1000}/600/600",
            "thumbnailUrl": f"https://picsum.photos/id/{i % 1000}/150/150",
        }
        for i in range(1, PHOTOS_COUNT + 1)
    ]


def _todos():
    return [
        {
            "id": i,
            "userId": ((i - 1) % USERS_COUNT) + 1,
            "title": f"Todo item {i}",
            "completed": i % 2 == 0,
        }
        for i in range(1, TODOS_COUNT + 1)
    ]


def _users():
    return [
        {
            "id": i,
            "name": f"User {i}",
            "username": f"user{i}",
            "email": f"user{i}@example.com",
            "phone": f"555-010{i}",
            "website": f"user{i}.example.com",
        }
        for i in range(1, USERS_COUNT + 1)
    ]


DATA = {
    "posts": _posts(),
    "comments": _comments(),
    "albums": _albums(),
    "photos": _photos(),
    "todos": _todos(),
    "users": _users(),
}

RESOURCE_META = [
    {"path": "/posts", "count": POSTS_COUNT},
    {"path": "/comments", "count": COMMENTS_COUNT},
    {"path": "/albums", "count": ALBUMS_COUNT},
    {"path": "/photos", "count": PHOTOS_COUNT},
    {"path": "/todos", "count": TODOS_COUNT},
    {"path": "/users", "count": USERS_COUNT},
]
