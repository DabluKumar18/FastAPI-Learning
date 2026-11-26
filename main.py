from fastapi import FastAPI

app = FastAPI()

#Home Route
@app.get("/")

def home():
    return {"message":"Hello world with Virtual Environment"}

#About Route
@app.get("/about")

def about():
    return {"Message": "This is About Page"}

#User Route
@app.get("/user")

def user():
    return {
        "user" : ["Dablu","Sumit","Vipul"]
    }