
#get method
from fastapi import FastAPI
app=FastAPI()
@app.get('/')
def home():
    return {"message": "Hello, World!"}

# get method
@app.get("/about")
def about():
    return {"message": "This is the about page."}

#get method
@app.get("/docs")
def docs():
    return {"message": "This is the docs page."}
