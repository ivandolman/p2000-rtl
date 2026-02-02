# P2000 RTL Receiver & Monitor

This project receives P2000 emergency service messages (Netherlands) using an RTL-SDR dongle, decodes them, and displays them on a local web interface. It includes features for categorization, real-time alerts, and file logging.

## Features
- **Plug & Play**: Automatically handles receiver disconnection and reconnection.
- **Web Interface**: Dark-mode UI with live message feed.
- **Filters**: Filter messages by Service (Ambulance, Fire, Police), City, or Priority.
- **Audio Alerts**: Plays a pager beep sound when a new message arrives.
- **Logging**: Saves unique messages to `messages.log` to prevent duplicates.
- **Dockerized**: Easy to deploy on Raspberry Pi or any Linux machine.
- **Low Resources**: Built with lightweight Python and Flask.

## Hardware Requirements
- RTL-SDR USB Dongle (RTL2832U)
- Antenna suitable for ~169.650 MHz

## Installation & Usage

### 1. Using Docker (Recommended)

You must pass the USB device to the container.

**Build the image (Required after any code change):**
```bash
docker build -t p2000-rtl .
```

**Run the container:**
```bash
# --device /dev/bus/usb is often required to access the dongle on Linux
docker run -d \
  --name p2000 \
  --restart unless-stopped \
  --device /dev/bus/usb \
  -p 8090:8090 \
  p2000-rtl
```

Access the web interface at `http://<your-ip>:8090`.

### 2. Running Locally (Python)

Requires `rtl-sdr` and `multimon-ng` installed on your host system.

```bash
# Install dependencies (macOS/Linux)
brew install rtl-sdr multimon-ng  # macOS
# sudo apt install rtl-sdr multimon-ng # Linux

# Install Python dependencies
uv sync

# Run the application
uv run python run.py
```

### Configuration
The default receiver command is:
`rtl_fm -f 169.650M -M fm -s 22050 -g 40 -p 0 | multimon-ng -a FLEX -t raw -f alpha /dev/stdin`

You can override this by passing `--command` to `run.py`.
The default port is **8090**. You can change it with `--port`.

## Project Structure
- `src/receiver.py`: Handles the `rtl_fm` subprocess and auto-reconnect logic.
- `src/decoder.py`: Parses raw FLEX strings into structured objects.
- `src/web.py`: Flask web server.
- `src/utils.py`: Contains city heuristics.
- `src/main.py`: Main entry point, handles logging and callbacks.
- `messages.log`: Local file where unique messages are stored.

## License
MIT
