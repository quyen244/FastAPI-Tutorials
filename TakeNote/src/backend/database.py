import psycopg2
from dotenv import load_dotenv
import os
import uuid
import json 

id = uuid.uuid4()
print(str(id))

# Load environment variables from .env
load_dotenv()

# Fetch variables
# DATABASE_URL = os.getenv("DATABASE_URL")

from supabase import create_client, Client

url = os.getenv('SUPABASE_URL') 
key = os.getenv('SUPABASE_KEY')

supabase: Client = create_client(url, key)


# 3.1 SELECT (lấy data)
response = supabase.table("notes").select("*").execute()
print('Notes: '  , response.data)



data_user = {
    'user_name' : "John Doe",
    'user_password': "password123"
}
print('Data to insert: ' , data_user)

try:
    response = supabase.table("users").insert(data_user).execute()
    print('Insert response: ' , response.data)
except Exception as e:
    print("Error inserting data: ", e)


data_note = {
    "user_id": response.data[0]['id'], 
    'content': "This is a note from Supabase"
}

print('Data to insert: ' , data_note)

try:
    response = supabase.table("notes").insert(data_note).execute()
    print('Insert response: ' , response.data)
except Exception as e:
    print("Error inserting data: ", e)



# 3.1 SELECT (lấy data)
# response = supabase.table("students").select("*").execute()
# print(response.data)
# 3.2 INSERT (thêm data)
# data = {
#     "name": "Quyen",
#     "age": 20
# }

# response = supabase.table("students").insert(data).execute()
# 3.3 UPDATE
# response = supabase.table("students") \
#     .update({"age": 21}) \
#     .eq("name", "Quyen") \
#     .execute()
# 3.4 DELETE
# response = supabase.table("students") \
#     .delete() \
#     .eq("name", "Quyen") \
#     .execute()
# 4. Filter / Query nâng cao
# # WHERE age = 20
# supabase.table("students").select("*").eq("age", 20).execute()

# # WHERE age > 18
# supabase.table("students").select("*").gt("age", 18).execute()

# # LIMIT
# supabase.table("students").select("*").limit(5).execute()
# 5. JOIN (tự động)

# Supabase tự detect foreign key:

# supabase.table("classes").select(
#     "id, name, students(id, name)"
# ).execute()