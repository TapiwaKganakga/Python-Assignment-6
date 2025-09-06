import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    print("🌍 Ubuntu-Inspired Image Fetcher")
    print('"I am because we are"\n')
    
    url = input("Enter the URL of an image to fetch: ").strip()
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)  # Ensure directory exists
    
    try:
        # Fetch image with timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Check if content is actually an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print("\n⚠️ The provided URL does not point to an image.")
            return
        
        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If filename missing or invalid, generate one
        if not filename or "." not in filename:
            ext = content_type.split("/")[-1]  # e.g., 'jpeg', 'png'
            filename = f"image_{uuid.uuid4().hex}.{ext}"
        
        filepath = os.path.join(save_dir, filename)
        
        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"\n✅ Image successfully fetched and saved as: {filepath}")
    
    except requests.exceptions.MissingSchema:
        print("\n⚠️ Invalid URL. Please provide a valid link.")
    except requests.exceptions.HTTPError as http_err:
        print(f"\n⚠️ HTTP error: {http_err}")
    except requests.exceptions.ConnectionError:
        print("\n⚠️ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("\n⚠️ Request timed out. Please try again later.")
    except Exception as e:
        print(f"\n⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()