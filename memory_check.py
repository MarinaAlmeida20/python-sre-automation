from pathlib import Path
import sys
import logging

def check_memory(usage_percent):
    logging.info(f"Memory Usage: {usage_percent:.2f}%")

    if usage_percent >= 90:
        logging.critical("CRITICAL: Memory usage is too high")
        return 2

    elif usage_percent >= 70:
        logging.warning("WARNING: Memory usage is elevated")
        return 1

    else:
        logging.info("OK: Memory usage is normal")
        return 0


def get_memory_usage():
    try:
        memory_current = int(
            Path("/sys/fs/cgroup/memory.current").read_text().strip()
        )

        memory_max = Path("/sys/fs/cgroup/memory.max").read_text().strip()

        if memory_max == "max":
            logging.warning("UNKNOWN: No memory limit configured")
            return None

        memory_max = int(memory_max)
        return (memory_current / memory_max) * 100

    except (FileNotFoundError, PermissionError, ValueError, OSError) as error:
        logging.error(f"ERROR: Unable to read memory metrics: {error}")
        return None

if __name__ == "__main__":
    usage_percent = get_memory_usage()

    if usage_percent is None:
        sys.exit(3)

    sys.exit(check_memory(usage_percent))
