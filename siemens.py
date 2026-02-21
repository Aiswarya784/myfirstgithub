import snap7
from snap7 import util
from snap7 import Area

client = snap7.client.Client()
client.connect("192.168.0.1", 0, 1)

if client.get_connected():
    print("Connected successfully")

# Create 2 bytes (for DBW = INT)
data = bytearray(2)

# Set INT value
util.set_int(data, 0, 123)

# Write to DB5.DBW4
client.write_area(Area.DB, 5, 4, data)

# Read back 2 bytes
read_data = client.read_area(Area.DB, 5, 4, 2)

value = util.get_int(read_data, 0)
print("Read value:", value)

client.disconnect()
