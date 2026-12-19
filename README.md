# raspi-zero-christmastree
Raspberry Pi Zero Christmas Tree PHAT

## Download
```
git clone git@github.com:denhyde/raspi-zero-christmastree.git
```

- `tree.py` is the required library downloaded from https://raw.githubusercontent.com/ThePiHut/rgbxmastree/master/tree.py
- `christmastree.py` is the main script

Make sure both Python files are executable:
```
cd /path/to/raspi-zero-christmastree
chmod +x *.py
```

## Configuration
Configure BRIGHTNESS, DELAY, CHANGES_PER_STEP, and STAR_COLOUR in the main `christmastree.py` script.

## Running
From within the project directory, run:
```
cd /path/to/raspi-zero-christmastree
python3 christmastree.py
```

Stop the script with Ctrl+C.
