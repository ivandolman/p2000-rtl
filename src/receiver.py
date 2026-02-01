import subprocess
import time
import threading
import logging
import os

class RTLReceiver:
    def __init__(self, callback, command):
        self.callback = callback
        self.command = command
        self.process = None
        self.running = False
        self.thread = None
        self.logger = logging.getLogger("RTLReceiver")

    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False
        if self.process:
            try:
                self.process.terminate()
            except:
                pass

    def _run_loop(self):
        while self.running:
            try:
                self.logger.info(f"Starting receiver command: {self.command}")
                # Use shell=True to allow pipes in the command
                # We use bash with pipefail so that if rtl_fm fails, the whole command fails
                final_command = f"set -o pipefail; {self.command}"
                
                self.process = subprocess.Popen(
                    final_command,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    shell=True,
                    executable="/bin/bash", # Require bash for pipefail
                    text=True,
                    bufsize=1,  # Line buffered
                    errors='replace'
                )

                # Read stdout line by line
                while self.running:
                    line = self.process.stdout.readline()
                    if not line:
                        if self.process.poll() is not None:
                            # Process finished
                            break
                        time.sleep(0.1)
                        continue
                        
                    self.callback(line.strip())

                # If loop exits, check return code
                rc = self.process.poll()
                stderr_out = self.process.stderr.read()
                
                if rc != 0:
                    self.logger.error(f"Receiver process exited with code {rc}")
                    if stderr_out:
                        self.logger.error(f"Stderr: {stderr_out}")
                else:
                    self.logger.info("Receiver process stopped normally.")

            except Exception as e:
                self.logger.error(f"Exception in receiver loop: {e}")

            if self.running:
                self.logger.info("Waiting 5 seconds before reconnecting...")
                time.sleep(5)
