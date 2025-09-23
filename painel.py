import board
import neopixel
import smbus2
import bme280
from time import sleep
import requests
from datetime import datetime
 
#DADOS DO SENSOR BME280
port = 1
address = 0x76
bus = smbus2.SMBus(port)
 
calibration_params = bme280.load_calibration_params(bus, address)
 
data = bme280.sample(bus, address, calibration_params)
 
PIXEL_PIN = board.D18
NUM_PIXELS = 158
#define o brilho
BRIGHTNESS = 0.6
#definição dos displays
DISPLAY1 = [   5,  86, 106, 101,  96,   0,  91 ]
DISPLAY2 = [  15,  71, 122, 116, 111,  81,  76 ]
DISPLAY3 = [  25,  55, 138, 133, 128,  65,  60 ]
DISPLAY4 = [  35,  40, 153, 148, 143,  50,  45 ]
 
#simbolos
TIME_TEMP_HUMI = [ 10, 20, 30 ]
#ponto
DECIMAL = 121
#ponto hora
DOISP = [ 70, 127 ]
INFO_TEMP = 0
INFO_TIME = 1
INFO_HUMI = 2
#definição de cor
COLOR_RED = ( 255, 0, 0 )
COLOR_GREEN = ( 0, 255, 0 )
COLOR_BLUE = ( 0, 0, 255 )
COLOR_MAGENTA = ( 255, 0, 255 )
COLOR_YELLOW = ( 255, 255, 0 )
COLOR_CYAN = ( 0, 255, 255 )
COLOR_WHITE = ( 255, 255, 255 )
 
#decodificar numero
#issubset: trabalhando com subconjuntos
#numeros depois de .issubset são os numeros que tem o segmento
def decode_number( number ):
 	return [ { number }.issubset( { 0, 2, 3, 5, 6, 7, 8, 9 } ), #a
          	 { number }.issubset( { 0, 1, 2, 3, 4, 7, 8, 9 } ), #b
          	 { number }.issubset( { 0, 1, 3, 4, 5, 6, 7, 8, 9 } ), #c
          	 { number }.issubset( { 0, 2, 3, 5, 6, 8, 9 } ), #d
          	 { number }.issubset( { 0, 2, 6, 8 } ), #e
          	 { number }.issubset( { 0, 4, 5, 6, 8, 9 } ), #f
          	 { number }.issubset( { 2, 3, 4, 5, 6, 8, 9 } ) ] #g
#função definir display
def set_display( display, number, color ):
 	decoded_number = decode_number( number )
 	for seg in range( 0, 7 ):
     	if decoded_number[seg]:
          	#define o segmento com 5 leds
          	for led in range( display[seg], display[seg]+5 ):
               	pixels[led] = color
def set_decimal( color ):
 	pixels[DECIMAL] = color
def set_doisp( color ):
 	pixels[DOISP[0]] = color
 	pixels[DOISP[1]] = color
 
def set_info( info, color ):
 	for led in range( TIME_TEMP_HUMI[info], TIME_TEMP_HUMI[info]+5 ):
     	pixels[led] = color
 
def clear():
 	pixels.fill( (0, 0, 0) )
 	pixels.show()
 
pixels = neopixel.NeoPixel( PIXEL_PIN, NUM_PIXELS, brightness=BRIGHTNESS, auto_write=False, pixel_order=neopixel.GRB )
 
#função temperatura
def set_temp(temp):
 	temperatura = data.temperature
 	if temperatura <= 14:
     	color = COLOR_BLUE
 	elif temperatura >= 24:
     	color = COLOR_RED
 	else:
     	color = COLOR_GREEN
 
 	set_info( INFO_TEMP, color )
 	set_display( DISPLAY1, temp[0], color )
 	set_display( DISPLAY2, temp[1], color )
 	set_display( DISPLAY3, temp[2], color )
 	set_decimal( color )
#função umidade
def set_hum(hum):
 	umidade = data.humidity
 	if umidade >= 70:
     	color = COLOR_MAGENTA
 	elif umidade < 60:
     	color = COLOR_YELLOW
 	else:
     	color = COLOR_GREEN
 
 	set_info( INFO_HUMI, color)
 	set_display( DISPLAY3, hum[0], color)
 	set_display( DISPLAY4,  hum[1], color )
 
clear();
while True:
 	#aqui da o print pro painel o numero entre display e color é o numero exibido
 	#DADOS NA REDE
 	umion = "{:.1f}".format(data.humidity)
 	pressao = "{:.1f}".format(data.pressure)
 	tempon = "{:.1f}".format(data.temperature)
 
 	try:
     	postData = {'oper': 'set',
                    	'Data': datetime.today().strftime('%Y-%m-%d'),
                    	'Hora': datetime.today().strftime('%H:%M:%S'),
                    	'Temperatura': ('%s °C' % (tempon)),
                    	'Humidade': ('%s %%RH' % (umion)),
                    	'Pressão Atmosférica': ('%s atm' % (pressao))}
     	x = requests.post('https://...', data=postData, timeout=2.0)
     	if x.text == "OK":
          	print("Dados atualizados")
 	except:
     	print("Não foi possível acessar o site")
#horario
 	clear()
 	dado3 = datetime.today().strftime('%H%M')
 	hora = [int(a) for a in str(dado3)]
 	set_info( INFO_TIME, COLOR_WHITE )
 	set_display( DISPLAY1, hora[0], COLOR_WHITE )
 	set_display( DISPLAY2, hora[1], COLOR_WHITE )
 	set_display( DISPLAY3, hora[2], COLOR_WHITE )
 	set_display( DISPLAY4, hora[3], COLOR_WHITE )
 	set_doisp( COLOR_WHITE )
 	pixels.show()
 	sleep(5.0)
 	clear()
 
#temperatura
 	dado = data.temperature * 10
 	num = int(dado)
 	temp = [int(a) for a in str(num)]
 	set_temp(temp)
 	pixels.show()
 	sleep(5.0)
 	clear()
 
#horario
 	dado3 = datetime.today().strftime('%H%M')
 	hora = [int(a) for a in str(dado3)]
 	set_info( INFO_TIME, COLOR_WHITE )
 	set_display( DISPLAY1, hora[0], COLOR_WHITE )
 	set_display( DISPLAY2, hora[1], COLOR_WHITE )
 	set_display( DISPLAY3, hora[2], COLOR_WHITE )
 	set_display( DISPLAY4, hora[3], COLOR_WHITE )
 	set_doisp( COLOR_WHITE )
 	pixels.show()
 	sleep(5.0)
 	clear()
 
#umidade
 	dado2 = data.humidity * 10
 	num2= int(dado2)
 	hum = [int(a) for a in str(num2)]
 	set_hum(hum)
 	pixels.show()
 	sleep(5.0)
