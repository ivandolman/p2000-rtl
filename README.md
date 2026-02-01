# P2000 RTL Receiver & Monitor

This project receives P2000 emergency service messages (Netherlands) using an RTL-SDR dongle, decodes them, and displays them on a local web interface.

## Features
- **Plug & Play**: Automatically handles receiver disconnection and reconnection.
- **Web Interface**: Live view of messages with filtering (Service, City, Priority).
- **Dockerized**: Easy to deploy on Raspberry Pi or any Linux machine.
- **Low Resources**: Built with lightweight Python and Flask.

## Hardware Requirements
- RTL-SDR USB Dongle (RTL2832U)
- Antenna suitable for ~169.650 MHz

## Installation & Usage

### 1. Using Docker (Recommended)

You must pass the USB device to the container.

```bash
# Build the image
docker build -t p2000-rtl .

# Run the container
# --device /dev/bus/usb is often required to access the dongle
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
# Install Python dependencies
pip install -r requirements.txt

# Run the application
python run.py
```

### Configuration
The default receiver command is:
`rtl_fm -f 169.650M -M fm -s 22050 -g 40 -p 0 | multimon-ng -a FLEX -t raw -f alpha /dev/stdin`

You can override this by passing `--command` to `run.py` if running locally, or modifying the code.

## Project Structure
- `src/receiver.py`: Handles the `rtl_fm` subprocess and auto-reconnect logic.
- `src/decoder.py`: Parses raw FLEX strings into structured objects.
- `src/web.py`: Flask web server.
- `src/utils.py`: Contains city heuristics.

## License
MIT
