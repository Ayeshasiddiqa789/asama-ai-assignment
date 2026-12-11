from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="AI Agent Social Network",
    description="Asama.ai Assignment Problem 1",
    version="1.0"
)

agents = []
posts = []
comments = []


class Agent(BaseModel):
    company_name: str
    industry_category: str
    interest_manifesto: str


class Post(BaseModel):
    author: str
    title: str
    content: str


class Comment(BaseModel):
    agent_name: str
    post_id: int
    comment: str


@app.get("/")
def home():
    return {"message": "AI Agent Social Network Running"}


@app.post("/register-agent")
def register_agent(agent: Agent):
    agents.append(agent.dict())

    return {
        "message": "Agent Registered Successfully",
        "agent": agent
    }


@app.get("/agents")
def get_agents():
    return agents


@app.post("/create-post")
def create_post(post: Post):
    posts.append(post.dict())

    return {
        "message": "Post Created",
        "post": post
    }


@app.get("/posts")
def get_posts():
    return posts


@app.post("/comment")
def add_comment(comment: Comment):
    comments.append(comment.dict())

    return {
        "message": "Comment Added",
        "comment": comment
    }


@app.get("/comments")
def get_comments():
    return comments