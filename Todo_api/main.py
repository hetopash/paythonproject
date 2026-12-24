
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from db import database
from sqlalchemy import insert, select, update, delete

app = FastAPI()

db = database()


# Model for creating a task
class Task(BaseModel):
    task_name: str


# Model for partially updating a task
class TaskUpdate(BaseModel):
    task_name: str | None = None
    is_completed: bool | None = None


# CREATE - Add a task
@app.post("/tasks")
def add_task(new_task: Task):

    query = insert(db.tasks).values(
        task_name=new_task.task_name
    )

    with db.engine.connect() as connection:
        connection.execute(query)
        connection.commit()

    return {
        "message": "Task added successfully",
        "task": new_task.task_name
    }


# READ - View all tasks
@app.get("/tasks")
def view_tasks():

    query = select(db.tasks)

    with db.engine.connect() as connection:
        result = connection.execute(query)
        tasks = result.mappings().all()

    return {
        "tasks": tasks
    }


# UPDATE - Partially update a task
@app.patch("/tasks/{task_id}")
def patch_task(task_id: int, updated_task: TaskUpdate):

    values = updated_task.model_dump(exclude_unset=True)

    if not values:
        raise HTTPException(
            status_code=400,
            detail="No fields provided"
        )

    query = (
        update(db.tasks)
        .where(db.tasks.c.task_id == task_id)
        .values(**values)
    )

    with db.engine.connect() as connection:
        result = connection.execute(query)
        connection.commit()

    if result.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task updated successfully",
        "task_id": task_id,
        "updated_fields": values
    }


# DELETE - Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    query = (
        delete(db.tasks)
        .where(db.tasks.c.task_id == task_id)
    )

    with db.engine.connect() as connection:
        result = connection.execute(query)
        connection.commit()

    if result.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully",
        "task_id": task_id
    }

