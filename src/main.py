import argparse
import logging
import signal
import sys
import hashlib
from .receiver import RTLReceiver
from .decoder import P2000Decoder
from .web import app, add_message

# Default command provided by user
DEFAULT_CMD = "rtl_fm -f 169.650M -M fm -s 22050 -g 40 -p 0 | multimon-ng -a FLEX -t raw -f alpha /dev/stdin"

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("Main")

decoder = P2000Decoder()

# Deduplication for file logging
SEEN_HASHES = set()
MAX_SEEN = 1000

def log_to_file(msg):
    # Create a unique hash for the message to detect duplicates
    # We use timestamp, capcodes, and text
    unique_str = f"{msg.raw_timestamp}|{' '.join(msg.capcodes)}|{msg.message_text}"
    msg_hash = hashlib.md5(unique_str.encode('utf-8')).hexdigest()
    
    if msg_hash in SEEN_HASHES:
        return

    SEEN_HASHES.add(msg_hash)
    if len(SEEN_HASHES) > MAX_SEEN:
        SEEN_HASHES.pop()
        
    try:
        with open("messages.log", "a", encoding="utf-8") as f:
            # Format: Timestamp | Service | Priority | City | Message
            f.write(f"{msg.raw_timestamp} | {msg.service} | {msg.priority or '-'} | {msg.city or '-'} | {msg.message_text}\n")
    except Exception as e:
        logger.error(f"Failed to write to log file: {e}")

def message_handler(line):
    try:
        msg = decoder.decode_line(line)
        if msg:
            logger.info(f"Decoded: [{msg.service}] {msg.message_text[:60]}...")
            add_message(msg)
            log_to_file(msg)
    except Exception as e:
        logger.error(f"Error decoding line: {e}")

def main():
    parser = argparse.ArgumentParser(description="P2000 RTL Receiver & Web Interface")
    parser.add_argument("--port", type=int, default=8090, help="Web server port")
    parser.add_argument("--command", type=str, default=DEFAULT_CMD, help="Receiver command")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    
    args = parser.parse_args()
    
    if args.debug:
        logging.getLogger().setLevel(logging.DEBUG)

    logger.info("Starting P2000 Receiver...")
    
    # Initialize Receiver
    receiver = RTLReceiver(callback=message_handler, command=args.command)
    receiver.start()

    # Handle Ctrl+C
    def signal_handler(sig, frame):
        logger.info("Shutting down...")
        receiver.stop()
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)

    # Start Web Server
    logger.info(f"Starting Web Server on port {args.port}")
    app.run(host='0.0.0.0', port=args.port, debug=False, use_reloader=False)

if __name__ == "__main__":
    main()
