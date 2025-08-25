import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import tkinter.font as tkFont
from PIL import Image, ImageTk
import json
from plant_health import assess_plant_health  # Import your existing functions

class PlantHealthGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌿 Plant Health Monitor Pro")
        self.root.geometry("1000x800")
        self.root.configure(bg='#f0f8f0')  # Light green background

        # Configure styles
        self.setup_styles()

        # Create the main interface
        self.create_interface()

    def setup_styles(self):
        """Configure beautiful styling"""
        style = ttk.Style()
        style.theme_use('clam')

        # Custom colors
        style.configure('Title.TLabel',
                       font=('Segoe UI', 24, 'bold'),
                       background='#f0f8f0',
                       foreground='#2d5a2d')

        style.configure('Header.TLabel',
                       font=('Segoe UI', 14, 'bold'),
                       background='#f0f8f0',
                       foreground='#2d5a2d')

        style.configure('Info.TLabel',
                       font=('Segoe UI', 11),
                       background='#f0f8f0',
                       foreground='#333333')

        style.configure('Success.TLabel',
                       font=('Segoe UI', 12, 'bold'),
                       background='#d4edda',
                       foreground='#155724')

        style.configure('Warning.TLabel',
                       font=('Segoe UI', 12, 'bold'),
                       background='#fff3cd',
                       foreground='#856404')

        style.configure('Danger.TLabel',
                       font=('Segoe UI', 12, 'bold'),
                       background='#f8d7da',
                       foreground='#721c24')

        style.configure('Analyze.TButton',
                       font=('Segoe UI', 12, 'bold'),
                       padding=(20, 10))

    def create_interface(self):
        """Create the main GUI interface"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Title section
        title_frame = ttk.Frame(main_frame)
        title_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 30))

        ttk.Label(title_frame, text="🌿 Plant Health Monitor Pro",
                 style='Title.TLabel').pack()
        ttk.Label(title_frame, text="AI-Powered Plant Diagnostics",
                 style='Info.TLabel').pack(pady=(5, 0))

        # Image selection section
        image_frame = ttk.LabelFrame(main_frame, text="📸 Select Plant Image",
                                   padding="20")
        image_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E),
                        pady=(0, 20))
        image_frame.columnconfigure(1, weight=1)

        ttk.Button(image_frame, text="📁 Choose Image",
                  command=self.select_image,
                  style='Analyze.TButton').grid(row=0, column=0, padx=(0, 20))

        self.image_path_var = tk.StringVar(value="No image selected")
        ttk.Label(image_frame, textvariable=self.image_path_var,
                 style='Info.TLabel').grid(row=0, column=1, sticky=tk.W)

        # Image preview
        self.image_preview_frame = ttk.Frame(image_frame)
        self.image_preview_frame.grid(row=1, column=0, columnspan=2, pady=(20, 0))

        # Analysis button
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(0, 20))

        self.analyze_button = ttk.Button(button_frame, text="🔬 Analyze Plant Health",
                                       command=self.analyze_plant,
                                       style='Analyze.TButton',
                                       state='disabled')
        self.analyze_button.pack()

        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var,
                                          maximum=100, length=400)
        self.progress_bar.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E),
                              pady=(0, 20))
        self.progress_bar.grid_remove()  # Hidden initially

        # Results section
        self.create_results_section(main_frame)

    def create_results_section(self, parent):
        """Create the results display section"""
        # Results container
        self.results_frame = ttk.LabelFrame(parent, text="🔬 Analysis Results",
                                          padding="20")
        self.results_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S),
                               pady=(0, 20))
        self.results_frame.columnconfigure(0, weight=1)
        self.results_frame.rowconfigure(2, weight=1)
        self.results_frame.grid_remove()  # Hidden initially

        # Plant identification
        self.plant_id_frame = ttk.Frame(self.results_frame)
        self.plant_id_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        self.plant_id_frame.columnconfigure(1, weight=1)

        # Health status with visual indicator
        self.health_frame = ttk.Frame(self.results_frame)
        self.health_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        self.health_frame.columnconfigure(1, weight=1)

        # Detailed results in scrollable frame
        self.create_scrollable_results()

    def create_scrollable_results(self):
        """Create scrollable area for detailed results"""
        # Create canvas and scrollbar
        canvas = tk.Canvas(self.results_frame, bg='white', height=300)
        scrollbar = ttk.Scrollbar(self.results_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=2, column=1, sticky=(tk.N, tk.S))

    def select_image(self):
        """Handle image selection"""
        file_path = filedialog.askopenfilename(
            title="Select Plant Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )

        if file_path:
            self.image_path_var.set(f"📄 {file_path.split('/')[-1]}")
            self.selected_image_path = file_path
            self.analyze_button.config(state='normal')
            self.show_image_preview(file_path)

    def show_image_preview(self, image_path):
        """Show a preview of the selected image"""
        try:
            # Clear previous preview
            for widget in self.image_preview_frame.winfo_children():
                widget.destroy()

            # Load and resize image
            image = Image.open(image_path)
            image.thumbnail((200, 200))
            photo = ImageTk.PhotoImage(image)

            # Display image
            image_label = ttk.Label(self.image_preview_frame, image=photo)
            image_label.image = photo  # Keep a reference
            image_label.pack(pady=(10, 0))

        except Exception as e:
            print(f"Error loading image preview: {e}")

    def analyze_plant(self):
        """Analyze the selected plant image"""
        if not hasattr(self, 'selected_image_path'):
            messagebox.showerror("Error", "Please select an image first!")
            return

        # Show progress
        self.progress_bar.grid()
        self.progress_var.set(10)
        self.root.update()

        try:
            # Call your existing analysis function
            self.progress_var.set(50)
            self.root.update()

            health_data = assess_plant_health(self.selected_image_path)

            self.progress_var.set(90)
            self.root.update()

            if health_data:
                self.display_results(health_data)
                self.results_frame.grid()  # Show results
            else:
                messagebox.showerror("Error", "Analysis failed. Please try another image.")

        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed: {str(e)}")
        finally:
            self.progress_var.set(100)
            self.root.after(1000, lambda: self.progress_bar.grid_remove())

    def display_results(self, health_data):
        """Display analysis results in beautiful GUI format"""
        result = health_data.get('result', {})

        # Clear previous results
        for widget in self.plant_id_frame.winfo_children():
            widget.destroy()
        for widget in self.health_frame.winfo_children():
            widget.destroy()
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Plant identification
        plant_info = result.get('is_plant', {})
        plant_confidence = plant_info.get('probability', 0) * 100

        if plant_info.get('binary'):
            ttk.Label(self.plant_id_frame, text="🌱",
                     font=('Segoe UI', 20)).grid(row=0, column=0, padx=(0, 10))
            ttk.Label(self.plant_id_frame, text=f"Plant Detected ({plant_confidence:.1f}% confidence)",
                     style='Success.TLabel').grid(row=0, column=1, sticky=tk.W)
        else:
            ttk.Label(self.plant_id_frame, text="❌",
                     font=('Segoe UI', 20)).grid(row=0, column=0, padx=(0, 10))
            ttk.Label(self.plant_id_frame, text=f"Not a Plant ({plant_confidence:.1f}% confidence)",
                     style='Danger.TLabel').grid(row=0, column=1, sticky=tk.W)

        # Health status
        health_info = result.get('is_healthy', {})
        health_probability = health_info.get('probability', 0) * 100

        if health_info.get('binary'):
            ttk.Label(self.health_frame, text="💚",
                     font=('Segoe UI', 20)).grid(row=0, column=0, padx=(0, 10))
            ttk.Label(self.health_frame, text=f"Healthy Plant! ({health_probability:.1f}% confidence)",
                     style='Success.TLabel').grid(row=0, column=1, sticky=tk.W)
        else:
            ttk.Label(self.health_frame, text="⚠️",
                     font=('Segoe UI', 20)).grid(row=0, column=0, padx=(0, 10))
            ttk.Label(self.health_frame, text=f"Needs Attention ({health_probability:.1f}% health score)",
                     style='Warning.TLabel').grid(row=0, column=1, sticky=tk.W)

        # Health progress bar
        health_bar_frame = ttk.Frame(self.health_frame)
        health_bar_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        health_bar_frame.columnconfigure(0, weight=1)

        health_progress = ttk.Progressbar(health_bar_frame, value=health_probability,
                                        maximum=100, length=300)
        health_progress.grid(row=0, column=0, sticky=(tk.W, tk.E))

        # Detailed analysis in scrollable area
        self.create_detailed_analysis(health_data)

    def create_detailed_analysis(self, health_data):
        """Create detailed analysis in scrollable frame"""
        result = health_data.get('result', {})

        # Disease analysis
        disease_info = result.get('disease', {})
        suggestions = disease_info.get('suggestions', [])

        if suggestions:
            ttk.Label(self.scrollable_frame, text="🎯 Most Likely Causes:",
                     style='Header.TLabel').pack(anchor=tk.W, pady=(0, 10))

            for i, issue in enumerate(suggestions[:5], 1):
                name = issue.get('name', 'Unknown')
                probability = issue.get('probability', 0) * 100

                # Issue frame
                issue_frame = ttk.LabelFrame(self.scrollable_frame, text=f"{i}. {name}")
                issue_frame.pack(fill=tk.X, pady=(0, 10), padx=(20, 0))

                # Probability bar
                prob_frame = ttk.Frame(issue_frame)
                prob_frame.pack(fill=tk.X, padx=10, pady=5)

                ttk.Label(prob_frame, text="Confidence:").pack(side=tk.LEFT)
                prob_bar = ttk.Progressbar(prob_frame, value=probability,
                                         maximum=100, length=200)
                prob_bar.pack(side=tk.LEFT, padx=(10, 10))
                ttk.Label(prob_frame, text=f"{probability:.1f}%").pack(side=tk.LEFT)

                # Recommendations
                self.add_recommendations(issue_frame, name)

    def add_recommendations(self, parent, issue_name):
        """Add recommendations based on issue type"""
        rec_frame = ttk.Frame(parent)
        rec_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        ttk.Label(rec_frame, text="💡 Recommendations:",
                 style='Info.TLabel').pack(anchor=tk.W)

        recommendations = []
        if any(word in issue_name.lower() for word in ['animalia', 'insecta', 'insect']):
            recommendations = [
                "🔍 Inspect leaves for insects",
                "🕳️ Look for holes or chew marks",
                "🌱 Check soil for pests",
                "💊 Consider pest treatment"
            ]
        elif 'fungi' in issue_name.lower():
            recommendations = [
                "💨 Improve air circulation",
                "💧 Reduce watering frequency",
                "✂️ Remove affected leaves",
                "🧪 Consider fungicide treatment"
            ]
        elif 'water' in issue_name.lower():
            recommendations = [
                "🕳️ Check soil drainage",
                "⏰ Adjust watering schedule",
                "🪣 Ensure proper drainage holes"
            ]

        for rec in recommendations:
            ttk.Label(rec_frame, text=f"  • {rec}",
                     style='Info.TLabel').pack(anchor=tk.W)

def main():
    root = tk.Tk()
    app = PlantHealthGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
