# 🛰️ ChittiSat – Raspberry Pi Pico Based Environmental Satellite

ChittiSat is a compact, fully functional **environmental monitoring satellite model** built using a **Raspberry Pi Pico** and a custom PCB.  
It collects real-time atmospheric and motion data and displays it in a beautifully designed **live dashboard**.

This project combines **embedded systems**, **multiple sensors**, and a **live visual telemetry interface**.

---

## 🚀 Features

- 🌡️ **Temperature Monitoring (BMP280)**
- 💧 **Humidity Monitoring (DHT11/DHT22)**
- 🏔️ **Pressure Measurement (BMP280)**
- 🌫️ **Air Quality Detection (MQ2)**
  - Smoke  
  - Methane  
  - LPG  
  - Hydrogen
- 🌀 **3-Axis Gyroscope & Accelerometer (MPU6050)**
- 📐 Real-time **3D orientation model**
- 🚦 Live device status (connected/disconnected)
- 🖥️ **Desktop Dashboard** for monitoring all data in real-time
- 💾 SD card data logging (optional)

---

## 📂 Project Structure

```
ChittiSat/
│
├── main.py
├── librarie/
│   ├── assistant.py
│   ├── basemq.py
│   ├── dht.py
│   ├── pressure.py
│   ├── gyro.py
│   ├── mq2.py
│   ├── sdcard.py
│   └── vector3d.py
│
├── Dashboard/
│   └── satellite_dashboard.exe   # your live UI
│
├── images/
│   ├── dashboard_view.jpg
│   ├── pcb_closeup.jpg
│   └── pcb_full.jpg
│
└── README.md
```

---

## 🖼️ Screenshots

### **📊 Live Telemetry Dashboard**
![Dashboard](images/dashboard_view.jpg)

### **🔧 Hardware – Custom PCB + Sensors**
![PCB Closeup](images/pcb_closeup.jpg)
![PCB Full](images/pcb_full.jpg)

---

## 🛠️ Hardware Used

| Component | Purpose |
|----------|---------|
| **Raspberry Pi Pico** | Main microcontroller |
| **MPU6050** | Gyroscope + Accelerometer |
| **BMP280** | Temperature, Pressure |
| **MQ2 Sensor** | Smoke, Methane, LPG, Hydrogen levels |
| **DHT11 / DHT22** | Humidity |
| **SD Card Module** | Data logging |
| **Custom PCB** | Compact satellite design |

---

## 🔌 Wiring / Connections

**I2C Bus (MPU6050 & BMP280)**  
- SDA → GP0  
- SCL → GP1  
- VCC → 3.3V  
- GND → GND  

**MQ2 Sensor**  
- A0 → ADC Pin (GP26)  
- VCC → 5V  
- GND → GND  

**DHT11/DHT22**  
- Data → GP15  
- VCC → 3.3V  
- GND → GND  

**SD Card Module**  
- SPI-SCK  → GP10  
- SPI-MOSI → GP11  
- SPI-MISO → GP12  
- CS       → GP13  

---

## 🧠 How it Works

### 1️⃣ Sensors collect data  
Temperature, humidity, gas levels, air pressure, and motion are constantly sampled.

### 2️⃣ Data is sent via serial  
The Pico streams data packets to the PC dashboard.

### 3️⃣ Dashboard Visualizes  
The desktop app shows:

- Weather parameters  
- Air quality meter  
- 3D orientation model  
- Altitude  
- Live device status  

---

## ▶️ Demo Video

📽️ **Watch the working model:**  
👉 _Add your link here (YouTube / Drive)_

---

## 🧪 Running the Project

### **On Pico**
1. Copy all `library` files + `main.py` to Pico.
2. Reboot the board.

### **On PC**
1. Go to `Dashboard/`
2. Open `satellite_dashboard.exe`
3. Select the COM port  
4. Click **Connect**

Your live satellite telemetry will appear instantly.

---

## 🌟 Future Improvements
- GPS module for latitude/longitude  
- Battery + solar charging for standalone mode  
- LoRa / WiFi transmission  
- Data analytics + cloud upload  

---

## 👨‍💻 Author
**Karthik U**  
Raspberry Pi Pico, Embedded Systems, PCB Design & UI Integration

---

## ⭐ If you like this project, give it a star!
