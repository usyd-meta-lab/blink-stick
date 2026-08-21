# BlinkStick MetaForge Integration

Control a BlinkStick USB LED from MetaForge experiment components via a local Python server.

## Requirements

- macOS
- Python 3 (pre-installed on macOS)
- BlinkStick USB device
- Python packages: `blinkstick`, `pyusb`, `libusb`

## Installation

1. Install dependencies:

```bash
sudo pip3 install blinkstick pyusb
brew install libusb
```

2. Place `blinkstick_server.py` and `Start BlinkStick.command` in the same folder (e.g. Desktop).

3. Make both executable (run once):

```bash
chmod +x ~/Desktop/"Start BlinkStick.command" ~/Desktop/blinkstick_server.py
```

## Usage

1. Plug in the BlinkStick.
2. Double-click **Start BlinkStick.command**.
3. Enter the administrator password when prompted.
4. The server runs at `http://localhost:8934` — leave the Terminal window open.

## MetaForge Component Setup

Add these `fetch()` calls in your MetaForge component **onLoadCode** fields.

**Turn on (blue):**

```javascript
fetch('http://localhost:8934/on', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ color: 'blue' })
}).catch(function(e) { console.error('BlinkStick error:', e); });
```

**Turn off:**

```javascript
fetch('http://localhost:8934/off', { method: 'POST' })
  .catch(function(e) { console.error('BlinkStick error:', e); });
```

**Pulse:**

```javascript
fetch('http://localhost:8934/pulse', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ color: 'green' })
}).catch(function(e) { console.error('BlinkStick error:', e); });
```

## API

All endpoints accept `POST` requests.

| Endpoint | Body | Description |
|----------|------|-------------|
| `/on` | `{ "color": "blue" }` | Set a steady color (any CSS color name) |
| `/off` | — | Turn the LED off |
| `/pulse` | `{ "color": "blue" }` | Pulse a color once |

## Stopping the Server

Close the Terminal window, or press `Ctrl+C` in the terminal where the server is running.
