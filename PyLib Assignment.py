import requests
import os
import hashlib
from urllib.parse import urlparse

def safe_filename(filename):
    """Ensure filename is safe for saving."""
    return filename.replace("/", "_").replace("\\", "_")

def file_hash(content):
    """Generate a hash for the file content to detect duplicates."""
    return hashlib.md5(content).hexdigest()

def fetch_image(url, seen_hashes):
    try:
        # Fetch the image with precautions
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Check content type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped {url} (Not an image, Content-Type: {content_type})")
            return None

        # Prevent duplicate downloads
        content_hash = file_hash(response.content)
        if content_hash in seen_hashes:
            print(f"⚠ Skipped duplicate image from {url}")
            return None
        seen_hashes.add(content_hash)

        # Extract filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"
        filename = safe_filename(filename)

        # Save the image
        os.makedirs("Fetched_Images", exist_ok=True)
        filepath = os.path.join("Fetched_Images", filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")
    return None

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs (comma-separated)
    urls = input("Please enter image URLs (separated by commas): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]

    seen_hashes = set()
    for url in urls:
        fetch_image(url, seen_hashes)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
