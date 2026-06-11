import os
import re

folder_path = "/Users/cyrus/projects/deepfake/LIDMark-main/dataset/image/celeba-hq_256"

for filename in os.listdir(folder_path):
    # Check if filename contains _128 or _256 before extension
    if re.search(r'_(128|256)\.', filename):
        # Remove the _128 or _256 suffix
        new_filename = re.sub(r'_(128|256)(?=\.)', '', filename)
        
        # Get full paths
        old_path = os.path.join(folder_path, filename)
        new_path = os.path.join(folder_path, new_filename)
        
        # Rename
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")

print("Done!")