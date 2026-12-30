



from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from controller.student_controller import router
from database import Base, engine


app = FastAPI()

# index.html যেন browser থেকে এই API-কে call করতে পারে
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

Base.metadata.create_all(engine)
app.include_router(router)
