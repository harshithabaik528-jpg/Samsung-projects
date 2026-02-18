from gpiozero import LED
from time import sleep
rled1 = LED(26)
rled2 = LED(0)
rled3 = LED(11)
rled4 = LED(17)
yled1 = LED(19)
yled2 = LED(5)
yled3 = LED(9)
yled4 = LED(27)
gled1 = LED(13)
gled2 = LED(6)
gled3 = LED(10)
gled4 = LED(22)
green_time = 4
yellow_time=4
red_delay = 3
def set_all_red(roads):
    for road in roads:
        road['red'].on()
        road['yellow'].off
        road['green'].off
def traffic_light():
    roads = [{'red':rled1,'yellow':yled1,'green':gled1},
             {'red':rled2,'yellow':yled2,'green':gled2},
             {'red':rled3,'yellow':yled3,'green':gled3},
             {'red':rled4,'yellow':yled4,'green':gled4}]
    set_all_red(roads)
    while True:
        for road in roads:
            set_all_red(roads)
            road['red'].off()
            road['yellow'].on()
            sleep(yellow_time)
            road['yellow'].off()
            road['green'].on()
            sleep(green_time)
            road['green'].off()
            road['red'].on()
            sleep(red_delay)
traffic_light()