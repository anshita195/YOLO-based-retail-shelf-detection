import json
import os
from pathlib import Path

def convert_to_yolo(json_file, output_dir):
    # Read JSON file
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    # Get image dimensions
    img_width = data['size']['width']
    img_height = data['size']['height']
    
    # Create output filename
    output_file = os.path.join(output_dir, os.path.basename(json_file).replace('.json', '.txt'))
    
    # Process each object
    with open(output_file, 'w') as f:
        for obj in data['objects']:
            # Get bounding box coordinates
            points = obj['points']['exterior']
            x1, y1 = points[0]
            x2, y2 = points[1]
            
            # Convert to YOLO format (x_center, y_center, width, height) normalized
            x_center = ((x1 + x2) / 2) / img_width
            y_center = ((y1 + y2) / 2) / img_height
            width = (x2 - x1) / img_width
            height = (y2 - y1) / img_height
            
            # Determine if it's a product or empty slot based on tags or other criteria
            # For now, we'll use a simple heuristic: if the area is very small, it might be an empty slot
            area = width * height
            class_id = 1 if area < 0.01 else 0  # 0 for product, 1 for empty slot
            
            # Write to file
            f.write(f"{class_id} {x_center} {y_center} {width} {height}\n")

def main():
    # Create output directory if it doesn't exist
    output_dir = "data/labels"
    os.makedirs(output_dir, exist_ok=True)
    
    # Process all JSON files
    json_dir = "Supermarket shelves/Supermarket shelves/annotations"
    for json_file in os.listdir(json_dir):
        if json_file.endswith('.json'):
            json_path = os.path.join(json_dir, json_file)
            convert_to_yolo(json_path, output_dir)
            print(f"Converted {json_file}")

if __name__ == "__main__":
    main() 