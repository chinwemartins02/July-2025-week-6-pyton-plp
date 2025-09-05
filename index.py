import requests
import os
from urllib.parse import urlparse
import hashlib

def sanitize_filename(filename):
    """
    Sanitize filename by removing query strings or invalid characters.
    """
    # Remove query params if any
    filename = filename.split("?")[0]
    # Basic sanitization: replace spaces with underscores
    filename = filename.replace(" ", "_")
    return filename

def generate_filename_from_url(url):
    """
    Generate a unique filename based on the URL hash if no valid filename found.
    """
    url_hash = hashlib.sha256(url.encode()).hexdigest()
    return f"image_{url_hash[:10]}.jpg"

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    url = input("Please enter the image URL: ").strip()

    # Create directory if it doesn't exist (Ubuntu principle: Sharing - organize content)
    os.makedirs("Fetched_Images", exist_ok=True)

    try:
        # Request the image with a timeout and headers for polite request
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0 (+https://yourdomain.example)"  # identify the tool responsibly
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad HTTP status

        # Check content-type to ensure it's an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith("image/"):
            print(f"✗ URL does not appear to point to an image. Content-Type: {content_type}")
            return
        
        # Extract filename from URL or generate one if missing or invalid
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        filename = sanitize_filename(filename)
        
        if not filename or "." not in filename:
            filename = generate_filename_from_url(url)
        
        filepath = os.path.join("Fetched_Images", filename)

        # Check if file already exists to prevent duplicates (Ubuntu principle: Respect)
        if os.path.exists(filepath):
            print(f"⚠️ Image already exists: {filename}. Skipping download.")
            return

        # Save image in binary mode (Ubuntu principle: Practicality)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except requests.exceptions.RequestException as e:
        # Handle all request-related errors gracefully
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


if __name__ == "__main__":
    main()
