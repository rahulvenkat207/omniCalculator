import math
import streamlit as st
import numpy as np
import datetime
import requests
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Function to retrieve weather data using OpenWeatherMap API
def get_weather_data(city):
    api_key = '251597c2f184b437e4411235bdd71fec'
    base_url = 'http://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': api_key, 'units': 'metric'}
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        data = response.json()
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        return temperature, humidity
    else:
        st.error(f'Error: Unable to fetch weather data for {city}')
        return None, None

# Function to calculate wet bulb temperature using the new formula
def calculate_wet_bulb_temperature(T, RH):
    # Convert RH to a ratio
    RH_ratio = RH 
    # Apply the new formula
    tw = T * math.atan(0.151977 * np.sqrt(RH_ratio + 8.313659)) + \
         0.00391838 * np.sqrt(RH_ratio*RH_ratio*RH_ratio) * math.atan(0.023101 * RH_ratio) - \
         math.atan(RH_ratio - 1.676331) + \
         math.atan(T + RH_ratio) - 4.686035
         
    return tw

# Function to plot the graph
def plot_graph(city_names):
    fig, ax = plt.subplots(figsize=(10, 6))

    # Initialize lists to store data
    wet_bulb_temps = []
    temperatures = []
    humidities = []

    # Fetch data for each city and store it
    for city_name in city_names:
        temp, humidity = get_weather_data(city_name)
        if temp is not None and humidity is not None:
            wet_bulb_temp = calculate_wet_bulb_temperature(temp, humidity)
            wet_bulb_temps.append(wet_bulb_temp)
            temperatures.append(temp)
            humidities.append(humidity)

    min_wet_bulb_temp = min(wet_bulb_temps) - 1
    max_wet_bulb_temp = max(wet_bulb_temps) + 1
    normalized_wet_bulb_temps = [(temp - min_wet_bulb_temp) / (max_wet_bulb_temp - min_wet_bulb_temp) for temp in wet_bulb_temps]

    ax.clear()

    scatter = ax.scatter(temperatures, humidities, s=np.array(normalized_wet_bulb_temps)*800, c=wet_bulb_temps, cmap='coolwarm', alpha=0.8)
    plt.colorbar(scatter, label='Wet Bulb Temperature (°C)')

    for i, txt in enumerate(city_names):
        ax.annotate(txt, (temperatures[i], humidities[i] + 0.2), textcoords="offset points", xytext=(0,10), ha='center', fontsize=10)

    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Relative Humidity (%)')

    # Remove top and right border
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    return fig

# Streamlit app
st.set_page_config(layout="wide", page_title="Omni Calculator")
st.title("🖩 Wet Bulb Calculator")

current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

city_options = [
    "Hyderabad", "Bengaluru", "Mumbai", "Jaipur", "Chandigarh", "Chennai", "Kolkata",
    "Lucknow", "Ahmedabad", "Surat", "Visakhapatnam", "Nagpur", "Amritsar", "Nashik",
    "Bhopal", "Agra", "Patna", "Kanpur", "Pune", "Jamshedpur", "Bhubaneswar", "Warangal",
    "Kochi", "Meerut", "Vijayawada", "Indore", "Vadodara", "Varanasi", "Faridabad",
    "Ghaziabad", "Coimbatore", "Mangaluru", "Dehradun", "Mysuru", "Ludhiana", "Rajkot",
    "Kalaburagi", "Belagavi", "Anantapur", "Madurai", "Raipur", "Salem", "Bikaner", "Jhansi",
    "Cuttack", "Ajmer", "Udaipur", "Prayagraj", "Aurangabad", "New Delhi", "Navi Mumbai"
]

additional_cities = [
    "Yamunanagar", "Warangal", "Vijayanagaram", "Vellore", "Unnao", "Uluberia", "Ulhasnagar", "Ujjain", "Udaipur",
    "Tumkur", "Tiruvottiyur", "Tiruppur", "Tirupati", "Tirunelveli", "Tiruchirappalli", "Thrissur", "Thoothukudi",
    "Thiruvananthapuram", "Thanjavur", "Tenali", "Tadipatri", "Tadepalligudem", "Suryapet", "Surendranagar Dudhrej",
    "Sultan Pur Majra", "Srikakulam", "Sri Ganganagar", "South Dumdum", "Sonipat", "Solapur", "Siwan", "Sirsa",
    "Singrauli", "Siliguri", "Sikar", "Shivpuri", "Shivamogga", "Shimla", "Shahjahanpur", "Serampore", "Secunderabad",
    "Satna", "Satara", "Sasaram", "Sangli-Miraj & Kupwad", "Sambhal", "Sambalpur", "Sambalpur", "Salem", "Saharsa",
    "Saharanpur", "Sagar", "Rourkela", "Rourkela", "Rohtak", "Rewa", "Raurkela Industrial Township", "Ratlam", "Rampur",
    "Ramagundam", "Rajpur Sonarpur", "Rajahmundry", "Raiganj", "Raichur", "Rae Bareli", "Purnia", "Puducherry",
    "Proddatur", "Patiala", "Parbhani", "Panvel", "Panipat", "Panihati", "Panchkula", "Pallavaram", "Pali", "Ozhukarai",
    "Orai", "Ongole", "North Dumdum", "Noida", "Nizamabad", "New Delhi", "Nellore", "Navi Mumbai Panvel Raigad",
    "Narasaraopet", "Nangloi Jat", "Nandyal", "Nanded", "Naihati", "Nagarcoil", "Nadiad", "Mysore", "Muzaffarpur",
    "Muzaffarnagar", "Murwara", "Munger", "Motihari", "Morvi", "Morena", "Moradabad", "Mirzapur", "Miryalaguda",
    "Mira-Bhayandar", "Mau", "Mathura", "Mango", "Mangalore", "Malegaon", "Malda", "Maheshtala", "Mahesana", "Madhyamgram",
    "Madanapalle", "Machilipatnam", "Loni", "Latur", "Kurnool", "Kulti", "Kozhikode", "Kottayam", "Korba", "Kollam",
    "Kolhapur", "Kochi", "Kishanganj", "Kirari Suleman Nagar", "Khora", "Kharagpur", "Khandwa", "Khammam", "Kavali",
    "Katihar", "Karnal", "Karimnagar", "Karawal Nagar", "Karaikudi", "Kamarhati", "Kakinada", "Kadapa", "Junagadh",
    "Jhansi", "Jehanabad", "Jaunpur", "Jamshedpur", "Jamnagar", "Jammu", "Jamalpur", "Jalna", "Jalgaon", "Jalandhar",
    "Imphal", "Ichalkaranji", "Hugli and Chinsurah", "Hubballi-Dharwad", "Hospet", "Hindupur", "Haridwar", "Hapur",
    "Haldia", "Hajipur", "Guwahati", "Gurgaon", "Guntur", "Guntakal", "Guna", "Gulbarga", "Gudivada", "Gorakhpur",
    "Gopalpur", "Gaya", "Gandhinagar", "Gandhidham", "Firozabad", "Fatehpur", "Farrukhabad", "Etawah", "Erode",
    "Eluru", "Durgapur", "Durg", "Dindigul", "Dhule", "Dharmavaram", "Dewas", "Deoghar", "Dehri", "Dehradun", "Davanagere",
    "Darbhanga", "Danapur", "Cuttack", "Chittoor", "Chapra", "Chandrapur", "Chandigarh", "Buxar", "Burhanpur", "Bulandshahr",
    "Bokaro", "Bilaspur", "Bikaner", "Bijapur", "Bihar Sharif", "Bidhan Nagar", "Bidar", "Bhusawal", "Bhubaneswar", "Bhiwani",
    "Bhiwandi", "Bhind", "Bhimavaram", "Bhilwara", "Bhilai", "Bhavnagar", "Bhatpara", "Bharatpur", "Bhalswa Jahangir Pur",
    "Bhagalpur", "Bettiah", "Berhampur", "Bellary", "Belgaum", "Begusarai", "Bathinda", "Bareily", "Bardhaman", "Barasat",
    "Baranagar", "Bally", "Bahraich", "Baharampur", "Bagaha", "Avadi", "Aurangabad", "Asansol", "Arrah", "Anantapur", "Anand",
    "Amroha", "Amravati", "Ambernath", "Ambattur", "Ambala", "Amaravati"
]

# Assume you have a function to retrieve temperature and humidity data for selected cities
def get_temperature_and_humidity(selected_cities):
    temperatures = []
    humidities = []
    for city in selected_cities:
        temperature, humidity = get_weather_data(city)
        temperatures.append(temperature)
        humidities.append(humidity)
    return temperatures, humidities

# Initialize an empty list to store selected cities
selected_cities = []

# Add a selectbox widget for users to select a city
selected_city = st.selectbox("Select a city", city_options)

# Append the selected city to the list of selected cities
if selected_city not in selected_cities:
    selected_cities.append(selected_city)

# Add weather data retrieval and wet bulb temperature calculation as before
temperature, humidity = get_weather_data(selected_city)

if st.button("calculate Wet bulb Temperature"):
    st.header("Results")
    # Calculate Wet Bulb Temperature
    tw = calculate_wet_bulb_temperature(temperature, humidity)
    # Display results
    st.write(f'⌚️Time:{current_time}')
    st.info(f'🌇City: {selected_city}')
    st.info(f'🌡Temperature: {temperature}°C')
    st.info(f'💧Humidity: {humidity}%')
    st.info(f'🌡Wet Bulb Temperature: {tw:.2f}°C')

# Plot heatmap for temperature vs humidity
temperatures, humidities = get_temperature_and_humidity(selected_cities)

# Create a DataFrame from the data
data = {"Temperature": temperatures, "Humidity": humidities}
df = pd.DataFrame(data)

# Plot heatmap using seaborn
plt.figure(figsize=(10, 6))
heatmap = sns.heatmap(df.pivot_table(index='Temperature', columns='Humidity', values='Temperature'), annot=True, fmt=".1f", cmap="YlGnBu")

plt.title("Temperature vs Humidity Heatmap")
plt.xlabel("Humidity (%)")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.yticks(rotation=0)

# Plot the graph
fig = plot_graph(selected_cities)

# Display the heatmap and the graph using Streamlit
st.pyplot(heatmap.figure)
st.pyplot(fig)
