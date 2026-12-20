# raspi-zero-christmastree
Raspberry Pi Zero Christmas Tree PHAT

## Download
Install and configure in your <user>'s ~/ directory.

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
### Dedicated local IP
On your router, configure a reserved local IP for your Raspberry Pi based on its MAC.
### Christmas Tree script
Configure BRIGHTNESS, DELAY, CHANGES_PER_STEP, and STAR_COLOUR in the main `christmastree.py` script.
### iPhone controls
1. Create a Christmas Tree service on your **Pi**:
```
mkdir -p ~/.config/systemd/user && cat > ~/.config/systemd/user/xmastree.service <<'EOF'
[Unit]
Description=Pi Hut RGB Christmas Tree

[Service]
WorkingDirectory=/absolute/path/to/raspi-zero-christmastree
ExecStart=/usr/bin/python3 christmastree.py
KillSignal=SIGINT
Restart=on-failure

[Install]
WantedBy=default.target
EOF
```
2. Enable and launch the service:
```
loginctl enable-linger <user> && systemctl --user daemon-reload && systemctl --user start xmastree
```
3. Check that the script is running and the tree is twinkling, then stop the service:
```
systemctl --user stop xmastree
```
4. On your **iPhone**, open the Shortcuts app and build the "on" button:
   4.1. Tap **+** to make a new shortcut and name it **Pi Tree On**.
   4.2. Search and add the action **Run Script Over SSH**. The iPhone may warn that you must enable...
   4.3. Fill in:
   - **Host**: Raspberry Pi's IP
   - **Port**: 22
   - **User**: your <user>
   - **Authentication**: SSH Key; choose an existing Shortcuts app's ED25519 SSH key or generate a new one
   4.4. Tap the **SSH Key** in the same screen and then **Copy Public Key** and send it to your PC (via Universal Clipboard, Air Drop, or Notes). Only the public half leaves the phone.
   4.5. In the same screen, in the **Script** box at the top, paste:
```
export XDG_RUNTIME_DIR=/run/user/$(id -u); systemctl --user start xmastree
```
   4.6. Do not run the Shortcut script yet.
5. On your **PC**, replace the two placeholders `PASTE-PHONE-PUBLIC-KEY-HERE`, `USER`, and `PI-IP` with your own values and run:
```
echo 'PASTE-PHONE-PUBLIC-KEY-HERE' | ssh -i ~/.ssh/id_rsa USER@PI-IP 'cat >> ~/.ssh/authorized_keys'
```
This will copy your iPhone Shortcuts app's public key to your Pi's ~/.ssh/authorized_keys file.
6. On your **iPhone**, tap the **Pi Tree On** shortcut to test it. The first time, it will ask you to confirm your Pi's host key - say yes. if the tree twinkles, make the "off" button. On the **iPhone**, in the Shortcuts app:
   6.1. Long-press **Pi Tree On** and choose Duplicate.
   6.2. Rename the copy to **Pi Tree Off**.
   6.3. In its **Script** box at the top, change the line to:
```
export XDG_RUNTIME_DIR=/run/user/$(id -u); systemctl --user stop xmastree
```

## Running
To get the Shortcut buttons on the **iPhone's** home screen, long-press each shortcut, choose **Share**, then **Add to Home Screen**. Siri will also respond to "Pi Tree On" and "Pi Tree Off" by name.
