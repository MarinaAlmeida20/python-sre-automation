import requests
import sys
import logging

def check_api(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        logging.info(f"API is healthy: {url}")
        return 0

    except requests.exceptions.Timeout:
        logging.error(f"API timeout: {url}")
        return 2

    except requests.exceptions.ConnectionError:
        logging.error(f"API connection error: {url}")
        return 2

    except requests.exceptions.HTTPError as error:
        logging.error(f"API HTTP error: {error}")
        return 1

    except requests.exceptions.RequestException as error:
        logging.error(f"API request error: {error}")
        return 2

def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    url = "https://jsonplaceholder.typicode.com/posts/1"

    logging.info("Starting API health check")

    exit_code = check_api(url)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
