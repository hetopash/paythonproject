from sqlalchemy import create_engine,MetaData,Table

class database:
    def __init__(self):
        self.engine = create_engine("postgresql+psycopg://postgres:het21200@localhost:5432/weather_db")

        metadata = MetaData()
        self.cities = Table(
            "cities",
            metadata,
            autoload_with=self.engine
        )
        self.weather_records  = Table(
            "weather_records",
            metadata,
            autoload_with = self.engine
        )
        