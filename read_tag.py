from smartcard.Exceptions import CardConnectionException
from smartcard.System import readers

r = readers()
print("Available readers:", r)

if r:
    reader = r[1]  # Broadcom Contactless SmartCard
    connection = reader.createConnection()
    try:
        # Use getStatusChange to see if a card is present
        connection.connect()  # or use try/except
        atr = connection.getATR()
        print("ATR:", [hex(x) for x in atr])
    except CardConnectionException:
        print(
            "No card detected or unable to connect. Make sure card is on the NFC zone."
        )
