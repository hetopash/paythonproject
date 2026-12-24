from sqlalchemy import create_engine,MetaData,Table
class database:
    def __init__(self):
        self.engine = create_engine("postgresql+psycopg://postgres:het21200@localhost:5432/todo_db")
        metadata  = MetaData()
        self.tasks  = Table(
            "tasks",
            metadata,
            autoload_with= self.engine
        )
