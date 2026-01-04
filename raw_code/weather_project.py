import requests
import pandas as pd
from datetime import datetime
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

# ---------------- WEATHER SCRAPER ---------------- #

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to fetch data for {city}")
        return None

    data = response.json()
    current = data["current_condition"][0]

    weather_info = {
        "city": city,
        "temperature_c": int(current["temp_C"]),
        "feels_like_c": int(current["FeelsLikeC"]),
        "humidity": int(current["humidity"]),
        "weather_description": current["weatherDesc"][0]["value"],
        "wind_speed_kmph": int(current["windspeedKmph"]),
        "pressure_hpa": int(current["pressure"]),
        "scraped_time": datetime.now()
    }

    return weather_info

# ---------------- MAIN PROGRAM ---------------- #

cities = ["Bangalore", "Chennai", "Delhi", "Mumbai"]
weather_data = []

for city in cities:
    data = get_weather(city)
    if data:
        weather_data.append(data)

# Convert to DataFrame
df = pd.DataFrame(weather_data)

# Save CSV
output_path = r"C:\Users\jeyar\Data eng\Project explanation\clean_weather_data.csv"
df.to_csv(output_path, index=False)
print("Weather scraping completed successfully!")
print(df)

# ---------------- SEND EMAIL ---------------- #

def send_email(sender_email, receiver_email, app_password, subject, body, attachment_path):
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject

    # Email body
    msg.attach(MIMEText(body, 'plain'))
    print('sucess')
    # Attach CSV
    with open(attachment_path, "rb") as attachment:
        part = MIMEBase('application', 'octet-stream')
        part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename= {os.path.basename(attachment_path)}')
        msg.attach(part)

    # Send email via Gmail SMTP
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

# ---------------- CONFIGURE EMAIL ---------------- #

sender_email = "vel08413@gmail.com"          # Your Gmail
receiver_email = "vel08413@gmail.com"       # Receiver
app_password = "ibip eqtl hrkq madu"          # Gmail App Password
subject = "Daily Weather Report"
body = "Hello,\n\nPlease find attached the latest weather report.\n\nRegards,\nRaj"

# Send the email
send_email(sender_email, receiver_email, app_password, subject, body, output_path)
