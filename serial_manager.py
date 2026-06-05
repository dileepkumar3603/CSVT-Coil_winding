import serial


try:

    arduino = serial.Serial(
        "COM4",      # Change based on the COM port Arduino is connected to
        115200,
        timeout=1
    )

    print(
        "Connected to Arduino"
    )

    while True:

        if arduino.in_waiting:

            data = (
                arduino.readline()
                .decode()
                .strip()
            )

            print(data)

except Exception as e:

    print(
        "Connection Error:"
    )

    print(e)