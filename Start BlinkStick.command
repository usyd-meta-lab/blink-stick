#!/bin/bash
echo "Starting BlinkStick server..."
echo "You may be asked for your password."
echo ""
sudo python3 "$(dirname "$0")/blinkstick_server.py"