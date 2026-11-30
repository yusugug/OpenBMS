# OpenBMS quick start

Open `index.html` in a browser to run the HVAC simulator. Adjust the setpoint and observe synthetic temperature, humidity, operating mode and alarms.

For authorized lab Modbus TCP equipment, install Python 3 and run `pip install -r requirements.txt`, then `python modbus_read.py 127.0.0.1 --port 502 --address 0`. Use your own test equipment details. The CLI is read-only and separate from the dashboard.

Early prototype; not a production or safety-rated controller. Contributions and tests are welcome.
