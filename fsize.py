import os

def get_folder_size(folder_path):
    total_size = 0

    for entry in os.scandir(folder_path):
        if entry.is_file():
            total_size += entry.stat().st_size
        elif entry.is_dir():
            total_size += get_folder_size(entry.path)

    return total_size


folder_path = input("Enter folder path: ")

if os.path.exists(folder_path):
    total_bytes = get_folder_size(folder_path)
    total_mb = total_bytes / (1024 * 1024)
    print(f"\nTotal size: {total_mb:.2f} MB")
else:
    print("Invalid folder path!")