""" PlayerScope Server for Pi Hut Xmas Tree V0.1, DaveP Dec 26
    Dave Parkinson, dhparki@outlook.com
    Requires dp_sockets.py, dp_tree.py
"""

from dp_sockets import ServerSocket
from dp_tree import DPXmasTree

class TreeServer(ServerSocket):
    """Tree Server socket inherits from ServerSocket"""

    def __init__(self, recv_buflen=1024, diag=0, brightness=0.5):
        super().__init__(recv_buflen, diag)
        self.add_action('ps_init', self.ps_init)
        self.add_action('spark', self.ps_sparkle, asynch=True)
        self.add_action('spec', self.ps_spectrum, asynch=True)
        self.tree = DPXmasTree(brightness=brightness, led_order=(6, 15, 16, 0, 7, 19, 24, 12, 23, 5, 
                                 14, 17, 1, 8, 20, 11, 13, 18, 22, 4, 
                                 2, 9, 21, 10, 3)) # Bottom to top
        
        self.spectrum8 = []
        for i in range(8):  
            self.spectrum8.append(self.tree.spectrum(i/8))

        self.spectrum25 = []
        for i in range(25):  
            self.spectrum25.append(self.tree.spectrum(i/25))

    def cleanup(self):
        self.tree.cleanup()

    def ps_init(self, dummy): 
        """Iniitialise for PlayerScope - return commands supported"""
        return [{'name': 'Sparkle', 'code': 'spark', 'width': 25, 'height': 32},
                {'name': 'Spectrum', 'code': 'spec', 'width': 8, 'height': 8}]     # Currently fixed 8 x 8

    def ps_spectrum(self, len): 
        """Receive spectrum from PlayerScope"""
        bytes = self.wait_bytes(len)
        self.tree.clear()
        xo = 0
        for i, b in enumerate(bytes):
            if b > 0:
                for led in range(xo, xo+b):
                    self.tree.set(led, self.spectrum8[i]) 
                xo += b
        self.tree.show()

    def ps_sparkle(self, len): 
        """Receive sparkle from PlayerScope"""
        bytes = self.wait_bytes(len)
        self.tree.clear()
        for i, b in enumerate(bytes):
            if b > 0:
                self.tree.set(i, self.spectrum25[i], b/32) 
        self.tree.show()

def main(local=False):
    ts = TreeServer(diag=1, brightness=0.5)

    try:
        ip_addr = '127.0.0.1' if local else ts.ensure_wifi()
        print(f'Running TreeServer on {ip_addr} - ^C to exit')
        ts.main_loop(ip_addr)
    except KeyboardInterrupt as e:
        print('\nTerminated by keyboard interrupt.')

    print('Quitting TreeServer')
    ts.cleanup()

if __name__== "__main__":
    # Run server test on localhost if "python tree_server.py local", else default ip address
    import sys
    
    local = len(sys.argv) > 1 and sys.argv[1].lower() == 'local'
    main(local)
