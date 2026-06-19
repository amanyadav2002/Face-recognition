import os
import urllib.request
import zipfile

def main():
    zip_url = "https://github.com/robaita/introduction_to_machine_learning/raw/main/dataset.zip"
    zip_path = "dataset.zip"
    extract_path = "."
    
    print(f"Downloading dataset from {zip_url}...")
    try:
        urllib.request.urlretrieve(zip_url, zip_path)
        print("Download complete.")
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        return

    print("Extracting dataset...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path)
        print("Extraction complete.")
    except Exception as e:
        print(f"Error extracting dataset: {e}")
        return

if __name__ == "__main__":
    main()
