from app.db import engine
from app.models import Base

'''
    1. When you have a large project then do not run 'python create_db.py'
       Command Because this will run only for small non module type project 
       where simple file structures are used.
    2. Use 'Python -m app.create_db' command so that you can run the file 
       without the worry of path and module error.
    3. What error i have encountered during the running this 'python create_db.py/python app/create_db.py'
       commands 
       - ModuleNotFoundError: No module named 'app'
'''

Base.metadata.create_all(bind=engine)
print("Database created successfully")


'''
    1. To confirm after run this file successfully audit.db is created
    2. to confirm the schema use sqlite command 
        - 'sqlite3 audio.db' (command)
        - sqlite interface will get opened
        - write '.schema audit_logs' command in sqlite 
        - schema information will get shown
        - after that exit the sqlite interface 
'''