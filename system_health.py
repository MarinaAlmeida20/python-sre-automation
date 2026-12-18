import argparse
import psutil
import sys
import logging

from memory_check import check_memory, get_memory_usage
from cpu_check import check_cpu
from api_health_check import check_api


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="SRE System Health Check"
    )

    parser.add_argument(
        "--cpu",
        type=float,
        help="Simulated CPU usage percentage"
    )

    parser.add_argument(
        "--memory",
        type=float,
        help="Simulated memory usage percentage"
    )

    args = parser.parse_args()

    for name, value in [
        ("CPU", args.cpu),
        ("Memory", args.memory)
    ]:
        if value is not None and not 0 <= value <= 100:
            parser.error(f"{name} usage must be between 0 and 100")

    return args


def main():
    args = parse_arguments()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info("=== SYSTEM HEALTH CHECK ===")

    if args.cpu is not None:
        cpu_usage = args.cpu
        logging.info("Using simulated CPU value")
    else:
        cpu_usage = psutil.cpu_percent(interval=1)

    cpu_status = check_cpu(cpu_usage)

    logging.info("--- MEMORY CHECK ---")

    if args.memory is not None:
        memory_usage = args.memory
        logging.info("Using simulated memory value")
    else:
        memory_usage = get_memory_usage()

    if memory_usage is None:
        memory_status = 3
        logging.warning("UNKNOWN: Cannot determine memory usage")
    else:
        memory_status = check_memory(memory_usage)

    logging.info("--- API CHECK ---")

    api_status = check_api(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    statuses = [cpu_status, memory_status, api_status]

    if 2 in statuses:
        overall_status = 2
        logging.critical("OVERALL: CRITICAL")
    elif 1 in statuses:
        overall_status = 1
        logging.warning("OVERALL: WARNING")
    elif 3 in statuses:
        overall_status = 3
        logging.warning("OVERALL: UNKNOWN")
    else:
        overall_status = 0
        logging.info("OVERALL: OK")

    return overall_status


if __name__ == "__main__":
    sys.exit(main())
