from datetime import datetime , timezone , timedelta
import os
import requests
def get_weather(city):
      api_key = os.environ.get("OPENWEATHER_API_KEY")
      url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
      response = requests.get(url) # This sends a GET request to the API using the requests module.
      if response.status_code == 200: # This checks if the response was successful (status code 200 means OK).
        weather_data = response.json()  # Converts the JSON data from the API into a Python dictionary.

        city_name = weather_data["name"]
        temp = weather_data["main"]["temp"]
        feels_like = weather_data["main"]["feels_like"]
        desc = weather_data["weather"][0]["description"]
        humidity = weather_data['main']['humidity']
        wind = weather_data['wind']['speed']
        pressure = weather_data['main']['pressure']
        cloudiness = weather_data['clouds']['all']
        visibility = weather_data.get('visibility', 0) / 1000
        sunrise_ts = weather_data['sys']["sunrise"]
        sunset_ts = weather_data["sys"]["sunset"]

        IST = timezone(timedelta(hours=5,minutes=30))  # Convert to local time (India Standard Time is UTC+5:30).
        # timezone() creates a timezone object that can be used to convert timestamps.
        # timedelta is used to represent a difference in time.
        sunrise = datetime.fromtimestamp(sunrise_ts,IST).strftime("%I:%M:%S %p")  # Convert UNIX timestamps to readable time local time zone.
        sunset = datetime.fromtimestamp(sunset_ts,IST).strftime("%I:%M:%S %p")  # Convert UNIX timestamps to readable time local time zone.

        return(f"weather in {city_name}:\n"
               f"Temperature: {temp} °C (Feels like: {feels_like} °C)\n"
               f"Condition: {desc.capitalize()}\n"
               f"Humidity: {humidity}%\n"
               f"Wind Speed: {wind} m/s\n"
               f"Visibility: {visibility:.1f} km\n"
               f"Cloud Cover: {cloudiness}%\n"
               f"Pressure: {pressure} hPa\n"
               f"Sunrise: {sunrise}\n"
               f"Sunset: {sunset}")

      else:
        return "city not found . Please check the spelling."

def chatbot():
  while True :
      user_input = input("Enter want to want to say:").lower()

      if 'bye' in user_input:
          print("Chatbot : Good Bye! Have a great day.\n")
          break

      elif any(word in user_input.split() for word in ["hi","hello"]): # generator expression
      # split function splits a string into a list of words, using spaces (by default) as the separator.
      # The function any() checks if any one of the values inside an iterable(generator expression) is True.
           print("Chatbot : Hello ! How are you.")

      elif 'fine' in user_input or 'amazing' in user_input or 'good' in user_input or 'excellent' in user_input or 'great' in user_input:
        print("Chatbot : Wow ! Great.")

      elif 'how are you' in user_input or "what about you" in user_input:
        print("Chatbot : I am also good.")

      elif 'who is your creator' in user_input or " who made you" in user_input or "who is your father" in user_input:
        print("Chatbot : I was created by an AI engineer Priyanshu Digari.")

      elif 'how old are you' in user_input or "your age" in user_input:
        print("Chatbot : I am immortal . I am timeless.")

      elif 'hobby' in user_input or 'like' in user_input or 'likes' in user_input or "favourite" in user_input:
        print("Chatbot : I am a chatbot and I only likes to talk to the beautiful and good listener like you.")

      elif "temperature" in user_input or "weather" in user_input or "humidity" in user_input or "condition" in user_input or "windspeed" in user_input:
          city = input("Which city's weather do you want to know? ").strip()
          # The .strip() function only removes leading and trailing spaces, not the spaces between words.
          print("Chatbot :", get_weather(city))

      elif "time" in user_input:
        current_time = datetime.now().strftime("%I:%M:%S %p")
        print(f"Chatbot : Current time is {current_time}")

      elif "date" in user_input:
        current_date = datetime.now().strftime("%A,%d %B %Y %m")
        print(f"Chatbot : Current date is {current_date}")

      else :
        print("Chatbot: I'm not sure how to respond to that. Try asking something else!")

chatbot()