import streamlit as st
import requests
from dotenv import load_dotenv
import os
load_dotenv()

st.set_page_config(page_title="Weather App",page_icon="❄️")
API_KEY = os.getenv("WEATHER_API_KEY")
st.title('Weather APP ❄️')
st.write('Enter the City and Click the Buttom to Fetch Weather data: ')
city = st.text_input('Enter The City Name: ').strip()
API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if(st.button("Fetch Weather Data")):
    response = requests.get(API_URL)
    if(response.status_code == 200):
        data = response.json()
        print(data)
        st.success("Weather Data Fetched Successfully ✅")
        #Fetach the weather data in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity'] 
        wind_speed = data['wind']['speed']
        Weather = data['weather'][0]['main']
        name = data['name']
        counntry = data['sys']['country']
        
        st.subheader(f"Weather Data for {city}🏙️, {counntry}🌍")
        col1,col2 = st.columns(2)
        
        col1.metric("Temperature ", f"🌡️{temperature} °C")
        col2.metric("Humidity ", f"💧{humidity} %")
        col1.metric("Wind Speed ", f"🍃{wind_speed} m/s")
        col2.metric("Weather ", f"☁️{Weather}")
    else:
        st.error("City Not Found ❌")
    
