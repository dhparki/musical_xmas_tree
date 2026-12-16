"""
An alternative to the Pi Hut RGBXmasTree sw at https://github.com/ThePiHut/rgbxmastree#rgbxmastree
The original is much more elegant and pythonic - but this is a bit faster.

The tree connects on pin 2 (5V), pin 22 (GPIO25 used for SPI CLOCK) and pin 32 (GPIO12 used for SPI MOSI).
It uses 25 APA102 ("DotStar"-compatible) LEDs connected by SPI.

Colours are held in colorzero format - so you can do things like tree.fill(Color('red')).
Note that you have to call tree.show() before anything actually happens!
"""

from gpiozero import SPIDevice
from our_utils import timeit
#from colorzero import Color, Hue
#from time import sleep

class DPXmasTree(SPIDevice):
    def __init__(self, numleds=25, brightness=0.5, mosi_pin=12, clock_pin=25, led_order=None):
        super().__init__(mosi_pin=mosi_pin, clock_pin=clock_pin)
        self.numleds = numleds
        self.led_order = led_order
        self.default_brightness = brightness
        self.buffer = bytearray(4 + 4*numleds + 5)  # 4 zero-bytes start, 4-bytes per led, 5 zero-bytes stop
        frame = self.makeframe((0,0,0), brightness) # Need to init to all black
        for i in range(numleds):
            self.set_frame(i, frame)

    def cleanup(self):
        """ Use an explicit cleanup rather than rely on __del__ """
        self.clear()
        self.show()
        self.close()

    @staticmethod
    def interpolate(startc, endc, fraction):
        """interpolate between two colours"""
        return [startc[i]*(1-fraction)+endc[i]*fraction for i in range(3)]

    @staticmethod
    def spectrum(fraction):
        """ return an approximate colour of the spectrum """
        if fraction < 0.25:
            return DPXmasTree.interpolate((1,0,0), (1,1,0), 4*fraction)
        if fraction < 0.5:
            return DPXmasTree.interpolate((1,1,0), (0,1,0), 4*fraction-1)
        if fraction < 0.75:
            return DPXmasTree.interpolate((0,1,0), (0,0,1), 4*fraction-2)

        return DPXmasTree.interpolate((0,0,1), (0.5,0,0.5), 4*fraction-3)

    # Make a single frame to output to the tree.  Note order B G R
    makeframe = staticmethod(lambda colour, brightness: (0b11100000 | round(brightness * 31), 
                    round(colour[2]*255), round(colour[1]*255), round(colour[0]*255)))

    def set_frame(self, lednum, frame):
        """ Set a frame to the tree """
        if self.led_order:
            lednum = self.led_order[lednum]
        self.buffer[4+4*lednum:4+4*lednum+4] = frame

    def set(self, lednum, colour, brightness=-1):
        """ Set one led """
        if brightness < 0:
            brightness = self.default_brightness
        self.set_frame(lednum, self.makeframe(colour, brightness))

    def fill(self, colour, brightness=-1):
        """ Fill the tree """
        if brightness < 0:
            brightness = self.default_brightness
        frame = self.makeframe(colour, brightness)
        for i in range(self.numleds):
            self.set_frame(i, frame)

    def clear(self):
        """ Clear the tree """
        self.fill((0,0,0))

    def show(self):
        """ Actually output to the tree """
        # Using gpiozero.SPIDevice._spi here is arguably a bit of a kludge - but it allows SPI on 
        # non-standard pins, and saves faffing around with permissions.  So I think it's a good kludge!
        self._spi.transfer(self.buffer)     # Takes around 10ms

@timeit
def spectrum_test():     # Timed test routine fillls the tree with a spectrum
    for i in range(tree.numleds):
        tree.set(i, tree.spectrum(i/tree.numleds))
    tree.show()

if __name__ == '__main__':
    tree = DPXmasTree(brightness=0.5, led_order=(6, 15, 16, 0, 7, 19, 24, 12, 23, 5, 
                                 14, 17, 1, 8, 20, 11, 13, 18, 22, 4, 
                                 2, 9, 21, 10, 3)) # Bottom to top
    try:
        print('Testing tree...')
        spectrum_test()
        input('Return to quit')
    finally:
        tree.cleanup()
