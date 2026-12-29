
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from db import database
from sqlalchemy import insert, select, update, delete

app = FastAPI()

db = database()

class Task(BaseModel):
    task_name: str


class TaskUpdate(BaseModel):
    task_name: str | None = None
    is_completed: bool | None = None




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

   
@app.get("/tasks")
def view_tasks():

    query = select(db.tasks)

    with db.engine.connect() as connection:
        result = connection.execute(query)
        tasks = result.mappings().all()

    return {
        "tasks": tasks
    }


@app.patch("/tasks/{task_id}")
def patch_task(task_id: int):

    query = (
        update(db.tasks)
        .where(db.tasks.c.task_id == task_id)
        .values(is_completed=True)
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
        "updated_fields": "is_completed = True"
    }

@app.put("/task/{task_id}")
def put_task(task_id: int,update_task: TaskUpdate):
    values = update_task.model_dump(exclude_unset=True)
    if not values:
            raise HTTPException(
                status_code=400,
                detail="No field provided"
            )
    select_query = select(db.tasks.c.is_completed).where(db.tasks.c.task_id  == task_id)
    with db.engine.connect() as connection:
        result = connection.execute(select_query)
        is_completed = result.scalar_one_or_none()
        
        if is_completed == True:
            query = update(db.tasks).where(db.tasks.c.task_id == task_id).values(task_name = update_task.task_name)
            result = connection.execute(query)
            connection.commit()
            if result.rowcount == 0:
                raise HTTPException(
                    status_code=400,
                    detail="Task not Found"
                )
        else:
            query = update(db.tasks).where(db.tasks.c.task_id == task_id).values(**values)
            result = connection.execute(query)
            connection.commit()
        if result.rowcount  == 0:
            raise HTTPException(
                status_code=400,
                detail="Task not found"
            )
    return {
        "message": "Task Updated sucessfully",
        "task_id": task_id,
        "updated_fields": values
    }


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

@app.get("/tasks/search/{task_id}")
def search_task(task_id: int):
    query = select(db.tasks).where(db.tasks.c.task_id == task_id)
    with db.engine.connect() as connection:
        result = connection.execute(query)
        if result.rowcount == 0:
            raise HTTPException(
                status_code=400,
                detail="No Task Found"
            )
        task = result.mappings().all()
    return{
        "task" : task
    }
    
