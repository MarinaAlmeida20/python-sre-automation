import psutil
import sys
import logging

def check_cpu(cpu_usage):
    logging.info(f"CPU Usage: {cpu_usage}%")

    if cpu_usage >= 90:
        logging.critical("CRITICAL: CPU usage is too high")
        return 2

    elif cpu_usage >= 70:
        logging.warning("WARNING: CPU usage is elevated")
        return 1

    else:
        logging.info("OK: CPU usage is normal")
        return 0


if __name__ == "__main__":
    cpu_usage = psutil.cpu_percent(interval=1)
    exit_code = check_cpu(cpu_usage)
    sys.exit(exit_code)
