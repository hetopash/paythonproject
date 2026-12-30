from db import  database
from weather import Weatherapi
from sqlalchemy import insert,MetaData,select,delete
from datetime import datetime

class WeatherApp:
    def __init__(self):
        self.w1 = Weatherapi()
        self.conn = database()

    def fetch_from_city(self):
        city_name = input("Enter the City Name: ")
        city = self.w1.get_coordinates(city_name)
        if city is None:
            print("City Not Found!!")
            return

        weather, timezone = self.w1.get_weather(
        city["longitude"],
        city["latitude"] 
        )
        print("======== Weather Report ========")
        print("City:", city["city_name"])
        print("Country:", city["country"])
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")
        print("Weather Code:", weather["weather_code"])
        print("Observation Time:", weather["time"])
        print("Timezone:" , timezone)
        print()
        with self.conn.engine.begin() as connection:
            query = select(self.conn.cities.c.city_id).where(
                self.conn.cities.c.city_name == city["city_name"],
                self.conn.cities.c.country == city["country"]
            )
            city_id = connection.execute(query).scalar_one_or_none()

            if city_id is None:
                query = insert(self.conn.cities).values(
                    city_name = city["city_name"],
                    country = city["country"],
                    latitude = city["latitude"],
                    longitude  = city["longitude"]
                ).returning(self.conn.cities.c.city_id)
                
                city_id  = connection.execute(query).scalar_one()
                print("City Inserted Sucessfully")
            query = insert(self.conn.weather_records).values(
            city_id=city_id,
            temperature=weather["temperature_2m"],
            humidity=weather["relative_humidity_2m"],
            wind_speed=weather["wind_speed_10m"],
            weather_code=weather["weather_code"],
            observed_at=datetime.fromisoformat(weather["time"]),
            fetched_at=datetime.now()
            )

            connection.execute(query)

            print("Weather Record Inserted Successfully!")
        
    
    def view_all_records(self):

        with self.conn.engine.connect() as connection:

            query = (
                select(
                    self.conn.weather_records,
                    self.conn.cities.c.city_name,
                    self.conn.cities.c.country
                )
                .join(
                    self.conn.cities,
                    self.conn.weather_records.c.city_id == self.conn.cities.c.city_id
                )
            )

            result = connection.execute(query)

            records = result.fetchall()

            if not records:
                print("No Weather Records Found!")
                return

            for record in records:
                print("==============================")
                print("City:", record.city_name)
                print("Country:", record.country)
                print("Temperature:", record.temperature, "°C")
                print("Humidity:", record.humidity, "%")
                print("Wind Speed:", record.wind_speed, "km/h")
                print("Weather Code:", record.weather_code)
                print("Observed At:", record.observed_at)
                print("Fetched At:", record.fetched_at)

    def search_by_city(self):
        city_name =  input("Enter city to be searched: ")
        with self.conn.engine.connect() as connection:
            query = select(
                self.conn.weather_records,self.conn.cities.c.city_name,self.conn.cities.c.country
                ).join(
                    self.conn.cities,self.conn.cities.c.city_id == self.conn.weather_records.c.city_id
                    ).where(self.conn.cities.c.city_name.ilike(city_name))
            result = connection.execute(query)
            records = result.fetchall()
            if not records:
                print("No Records Found!!!")
                return
            for record in records:
                print("==============================")
                print("City:", record.city_name)
                print("Country:", record.country)
                print("Temperature:", record.temperature, "°C")
                print("Humidity:", record.humidity, "%")
                print("Wind Speed:", record.wind_speed, "km/h")
                print("Weather Code:", record.weather_code)
                print("Observed At:", record.observed_at)
                print("Fetched At:", record.fetched_at)

    def delete_record(self):
        record_id = int(input("Enter record id to be deleted : "))
        with self.conn.engine.begin() as connection:
            query = delete(self.conn.weather_records).where(self.conn.weather_records.c.record_id == record_id)
            result = connection.execute(query)
            if result.rowcount == 0:
                print("No record found")
            else:
                print("record deleted sucessfully")





def main():
    weather = WeatherApp()
    choice = 0
    while choice  != 5:
        print("======== Weather App ========")
        print("1...Fetch Weather From City")
        print("2...View all Weather records")
        print("3...Searcch Weather by City")
        print("4...Delete a Weather Record")
        print("5...Exit")
        print()
        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                weather.fetch_from_city()
            case 2:
                weather.view_all_records()
            case 3:
                weather.search_by_city()
            case 4:
                weather.delete_record()
            case 5:
                print("Exitted Sucessfully!!!")
            case _:
                print("Invalid Choice!!") 

if __name__ == "__main__":
    main()