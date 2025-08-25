from plant_health import assess_plant_health, display_results
import tkinter as tk
from tkinter import filedialog

def get_image_path():
    """
    Open file picker dialog to select image
    Returns: file path or None if cancelled
    """
    root = tk.Tk()
    root.withdraw()  # Hide the main tkinter window

    file_path = filedialog.askopenfilename(
        title="Select your plant photo",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ]
    )

    root.destroy()  # Clean up
    return file_path

def main():
    print("🌱 Plant Health Monitor")
    print("Choose how to select your image:")
    print("1. File picker dialog")
    print("2. Type file path")

    choice = input("Enter choice (1 or 2): ")

    if choice == "1":
        image_path = get_image_path()
        if not image_path:  # User cancelled
            print("No file selected. Exiting.")
            return
    else:
        image_path = input("Enter path to plant image: ")

    print(f"Analyzing {image_path}...")

    health_data = assess_plant_health(image_path)

    if health_data is None:
        print("❌ Analysis failed. Check your image path and try again.")
        return

    display_results(health_data)


if __name__ == "__main__":
    main()
