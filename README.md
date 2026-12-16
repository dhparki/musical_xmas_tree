# musical_xmas_tree

Pi Hut 3D RGB Xmas Tree flashes in time to audio spectrum.  Raspberry Pi 3/4/5, Python.  Requires an old Pi Hut tree, and dhparki PlayerScope.  Hand-crafted code - no AI!

## Description

I wanted my Pi Hut 3D RBG Xmas Tree - now sadly discontinued - to flash in time to Xmas music.  I ended up writing a simple "tree server", using a WiFi link to my PlayerScope program.

## Video

https://www.dhparki.com/video/XmasTree26.mp4

## Installing

Obviously you need a Pi Hut 3D Xmas Tree - now sadly discontinued, but doubtless still to be found.  Install the tree server files to a directory on the same machine (on the SD drive not on a USB stick, as for some reason the tree's SPI routines don't like this).

You also need the PlayerScope program installed on the same machine, or a different Pi on the same network.  See https://github.com/dhparki/PlayerScope .

## Executing program

If you are running PlayerScope on the same Pi as the tree then you probably want to connect to the tree server using localhost.  To do this, execute runlocal.sh in a terminal.  If you are running PlayerScope on a different Pi on the same network, use run.sh.

Then run PlayerScope, enter the IP address for the tree server - 127.0.0.1 for local host, or use the address reported by the server if running over a network.  Click Connect, select an effect (currently 'Sparkle' or 'Specrum'), then open an audio file, playlist or directory and hit Play.  If you want to make fine adjustments to the display, select Spectrum and use the sliders.

![PlayerScope screen grab](playerscope.png)

## Documentation

See the docstrings in the code.

## Authors

Code hand-crafted by Dave Parkinson, dhparki@outlook.com
See credits inline for various borrowings.

## Version History

    V0.1 First GitHub release December 26

## License

MIT License - Feel free to modify and distribute
