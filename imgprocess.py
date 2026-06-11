import os
import argparse
from PIL import Image
from concurrent.futures import ProcessPoolExecutor, as_completed
from tqdm import tqdm

def resize_image(image_path, output_base_dir, sizes=[128, 256]):
    """Resize a single image to multiple resolutions."""
    try:
        with Image.open(image_path) as img:
            img = img.convert('RGB')
            basename = os.path.basename(image_path)
            name, ext = os.path.splitext(basename)
            
            for size in sizes:
                output_dir = os.path.join(output_base_dir, f"{size}x{size}")
                os.makedirs(output_dir, exist_ok=True)
                
                # Maintain aspect ratio, then center crop to square
                img_resized = img.resize((size, size), Image.Resampling.LANCZOS)
                
                output_path = os.path.join(output_dir, f"{name}_{size}{ext}")
                img_resized.save(output_path, quality=95)
            return True
    except Exception as e:
        print(f"Error processing {image_path}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input_dir', type=str, required=True, help='Folder with original images')
    parser.add_argument('--output_dir', type=str, default='./processed_images', help='Output directory')
    parser.add_argument('--workers', type=int, default=8, help='Number of parallel workers')
    args = parser.parse_args()
    
    # Collect all image files
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    all_images = [
        os.path.join(args.input_dir, f) for f in os.listdir(args.input_dir)
        if f.lower().endswith(image_extensions)
    ]
    
    print(f"Found {len(all_images)} images to process")
    
    # Process in parallel
    successful = 0
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(resize_image, img_path, args.output_dir): img_path 
                   for img_path in all_images}
        
        for future in tqdm(as_completed(futures), total=len(all_images), desc="Processing"):
            if future.result():
                successful += 1
    
    print(f"Successfully processed {successful}/{len(all_images)} images")

if __name__ == '__main__':
    main()