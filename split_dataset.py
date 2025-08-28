import os
import shutil
import random
from pathlib import Path

def create_directory(dir_path):
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

def copy_files(src_files, dest_dir, is_label=False):
    for file in src_files:
        src_path = os.path.join('data', 'images' if not is_label else 'labels', file)
        if is_label:
            # Remove .jpg from the filename for label files
            dest_file = file.replace('.jpg.txt', '.txt')
        else:
            dest_file = file
        dest_path = os.path.join(dest_dir, dest_file)
        shutil.copy2(src_path, dest_path)

def main():
    # Create directories
    for split in ['train', 'val', 'test']:
        create_directory(f'data/{split}/images')
        create_directory(f'data/{split}/labels')

    # Get all image files
    image_files = [f for f in os.listdir('data/images') if f.endswith('.jpg')]
    random.shuffle(image_files)

    # Calculate split sizes
    total_files = len(image_files)
    train_size = int(0.7 * total_files)
    val_size = int(0.2 * total_files)
    test_size = total_files - train_size - val_size

    # Split files
    train_files = image_files[:train_size]
    val_files = image_files[train_size:train_size + val_size]
    test_files = image_files[train_size + val_size:]

    # Copy files to respective directories
    copy_files(train_files, 'data/train/images')
    copy_files(val_files, 'data/val/images')
    copy_files(test_files, 'data/test/images')

    # Copy corresponding label files
    copy_files([f.replace('.jpg', '.jpg.txt') for f in train_files], 'data/train/labels', is_label=True)
    copy_files([f.replace('.jpg', '.jpg.txt') for f in val_files], 'data/val/labels', is_label=True)
    copy_files([f.replace('.jpg', '.jpg.txt') for f in test_files], 'data/test/labels', is_label=True)

    print(f"Dataset split complete:")
    print(f"Training set: {len(train_files)} images")
    print(f"Validation set: {len(val_files)} images")
    print(f"Test set: {len(test_files)} images")

def create_data_yaml():
    # Create data.yaml file for YOLOv5
    yaml_content = """# Train/val/test sets
path: data  # dataset root dir
train: train/images  # train images (relative to 'path')
val: val/images  # val images (relative to 'path')
test: test/images  # test images (optional)

# Classes
names:
  0: product  # class names
  1: price_tag  # price tag class
  2: empty_slot  # empty slot class
"""
    
    with open('data/data.yaml', 'w') as f:
        f.write(yaml_content)
    print("Created data.yaml file")

if __name__ == "__main__":
    # Set random seed for reproducibility
    random.seed(42)
    
    # Split the dataset
    main()
    
    # Create data.yaml
    create_data_yaml() 