from fastapi import HTTPException
from main import app
from model import User
from database import user_collection
from bson import ObjectId

@app.post("/register_user")
async def register_user(diya_huya_user:User):

  my_dict=diya_huya_user.model_dump()

  result = await user_collection.insert_one(my_dict)

  return {
        "message": "User created",
        "id": str(result.inserted_id)
    }

@app.get("/get_all")
async def get_all_users():
      users=[]

      cursor=user_collection.find()

      async for document in cursor:
        document["_id"] = str(document["_id"])

        users.append(document)

      return users

@app.put("/update_user/{user_id}")
async def update(user_id:str,user:User):
   
   result=await user_collection.update_one(
      {"_id": ObjectId(user_id)},
      {"$set": user.model_dump()} )
      
   
   if result.matched_count == 0:
    raise HTTPException(status_code=404, detail="User not found")
   
   return {"message": "User updated"}
    


@app.delete("/users/{user_id}")
async def delete_user(user_id: str):

    result = await user_collection.delete_one({"_id": ObjectId(user_id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User deleted"}
