from fastapi import FastAPI
import asyncio
app=FastAPI()

@app.get("/")
async def root_func():
    return{
        "message": "Welcome to our Book shop "
    }