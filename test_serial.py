import serial

arduino = serial.Serial(
    'COM4',      # Change to your COM port
    115200,
    timeout=1
)

while True:
    if arduino.in_waiting:
        data = arduino.readline().decode().strip()
        print(data)