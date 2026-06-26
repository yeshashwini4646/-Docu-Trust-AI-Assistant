from auth_db import users_collection

users_collection.insert_one(
    {
        "name": "Test",
        "email": "test@test.com",
        "password": "123"
    }
)

print("Inserted Successfully")