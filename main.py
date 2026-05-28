from time import sleep
from ulora import LoRa, ModemConfig, SPIConfig
import time

from machine import SPI, Pin

spi = SPI(1,
          baudrate=1000000,
          sck=Pin(14),
          mosi=Pin(15),
          miso=Pin(12))
cs = Pin(13, Pin.OUT)
print("SPI OK")

#Lora Parameters
RFM95_RST = 21
RFM95_SPIBUS = (1, 14, 15, 12)
RFM95_CS = 13 # Problema 
RFM95_INT = 20
RF95_FREQ = 915.0
RF95_POW = 15
CLIENT_ADDRESS = 1
SERVER_ADDRESS = 2

#Inicializar radio
lora = LoRa(RFM95_SPIBUS, RFM95_INT, CLIENT_ADDRESS, RFM95_CS,
            reset_pin=None, freq=RF95_FREQ,tx_power=RF95_POW, acks=True)

#Loop and send data
while True:
    lora.send_to_wait("Este es un mensaje de prueba", SERVER_ADDRESS)
    print("Enviado")
    sleep(10)