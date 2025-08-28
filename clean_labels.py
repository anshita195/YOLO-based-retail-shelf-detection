import os

def clean_labels():
    """Remove duplicate label files with .jpg.txt extension."""
    for split in ['train', 'val', 'test']:
        label_dir = f'data/{split}/labels'
        if not os.path.exists(label_dir):
            continue
        
        print(f"\nCleaning {split} set...")
        for label_file in os.listdir(label_dir):
            if label_file.endswith('.jpg.txt'):
                label_path = os.path.join(label_dir, label_file)
                os.remove(label_path)
                print(f"Removed {label_file}")

if __name__ == "__main__":
    clean_labels() 