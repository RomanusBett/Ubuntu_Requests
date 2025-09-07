import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url: str, content: bytes) -> str:
    """
    Extracts a filename from the URL, or generates a unique one based on the image content.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename or "." not in filename:
        file_hash = hashlib.md5(content).hexdigest()[:8]
        filename = f"image_{file_hash}.jpg"

    return filename


def download_image(url: str, folder: str = "Fetched_Images"):
    """
    Downloads a single image from the provided URL and saves it into the specified folder.
    Handles errors gracefully in the Ubuntu spirit of respect and community.
    """
    try:
        os.makedirs(folder, exist_ok=True)

        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, Content-Type={content_type})")
            return

        filename = get_filename_from_url(url, response.content)
        filepath = os.path.join(folder, filename)

        if os.path.exists(filepath):
            print(f"✗ Skipped: {filename} already exists.")
            return

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (separated by commas): ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            download_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
