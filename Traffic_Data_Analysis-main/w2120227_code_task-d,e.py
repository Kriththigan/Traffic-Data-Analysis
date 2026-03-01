import tkinter as tk
from w2120227_code import main #import a,b,c
import csv

class HistogramApp:
    def __init__(self):
        try:
            from w2120227_code import date, month, year  #import date month year

            # Initialize Tkinter window
            self.master = tk.Tk()
            self.master.title("Histogram")

            # Create an empty graph_frame to avoid AttributeError
            self.graph_frame = tk.Frame(self.master)
            self.graph_frame.grid(row=2, column=0, columnspan=2, padx=55, pady=20)

            # Load data and create widgets
            self.load_data(f"traffic_data{date}{month:02}{year}.csv")
            self.create_widgets()

            # Generate initial bar graph
            self.create_bar_graph()

            # Start application loop
            self.master.mainloop()

            

        except FileNotFoundError:
            print(f"File traffic_data{date}{month:02}{year}.csv not found. Please select a valid file.")

            
    def load_data(self, file_name):
        from w212027_code import date,month,year
        # Reset the data before loading new file
        self.hour_counts_Elm = [0] * 24
        self.hour_counts_Han = [0] * 24

        try:
            with open(file_name, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip the header row

                for row in reader:
                    if len(row) >= 9 and row[0] == "Elm Avenue/Rabbit Road":
                        hour = int(row[2].split(":")[0])  # Extract hour from time
                        self.hour_counts_Elm[hour] += 1

                    if len(row) >= 9 and row[0] == "Hanley Highway/Westway":
                        hour = int(row[2].split(":")[0])  # Extract hour from time
                        self.hour_counts_Han[hour] += 1

            self.create_bar_graph()  # Call to create the graph with updated data

        except FileNotFoundError:

            raise FileNotFoundError
            
        

    def create_widgets(self):   #some of widgets here from chatgpt and likedin learning
        from w2120227_code import date,month,year
        # Heading
        self.heading = tk.Label(
            self.master,
            text=f"Histogram of Vehicle Frequency per Hour ({date}/{month:02}/{year})",
            font=("Arial", 20, "bold")
        )
        self.heading.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        # Box and label frame
        self.box_and_label_frame = tk.Frame(self.master)
        self.box_and_label_frame.grid(row=1, column=0, padx=20, pady=5, sticky="w")

        # Elm Avenue box and label
        self.elm_box = tk.Frame(self.box_and_label_frame, width=20, height=20, borderwidth=2, relief="solid", bg="blue")
        self.elm_box.grid(row=0, column=0, padx=(0, 5), sticky="w")
        self.elm_label = tk.Label(self.box_and_label_frame, text="Elm Avenue/Rabbit Road", font=("Arial", 12))
        self.elm_label.grid(row=0, column=1, sticky="w")

        # Hanley Highway box and label
        self.han_box = tk.Frame(self.box_and_label_frame, width=20, height=20, borderwidth=2, relief="solid", bg="red")
        self.han_box.grid(row=1, column=0, padx=(0, 5), pady=5, sticky="w")
        self.han_label = tk.Label(self.box_and_label_frame, text="Hanley Highway/Westway", font=("Arial", 12))
        self.han_label.grid(row=1, column=1, sticky="w")

        # Graph frame
        self.graph_frame = tk.Frame(self.master)
        self.graph_frame.grid(row=2, column=0, columnspan=2, padx=55, pady=20)

        # Label for hours
        self.hours_label = tk.Label(self.master, text="Hours 00:00 to 24:00")
        self.hours_label.grid(row=3, column=0, padx=650, pady=(0, 20), sticky="nsew")


    def create_bar_graph(self):#some of widgets here from chatgpt and likedin learning

        
        # Clear the previous graph by removing the frame and recreating it
        for widget in self.graph_frame.winfo_children():
            widget.destroy()  # Destroy all existing widgets inside the graph_frame

        # Remove the graph_frame from the window (self.master) before recreating it
        self.graph_frame.grid_forget()  # Forget the previous grid (remove it from the layout)

        # Recreate the graph_frame (this effectively "resets" the frame)
        self.graph_frame = tk.Frame(self.master)
        self.graph_frame.grid(row=2, column=0, columnspan=2, padx=55, pady=20)

        # Data for the new bar graph
        max_height = 400
        max_value = max(max(self.hour_counts_Elm), max(self.hour_counts_Han))
        scale = max_height / max_value if max_value > 0 else 1  # Prevent division by zero

        # Draw x-axis line
        x_axis = tk.Frame(self.graph_frame, bg="black", height=2, width=1200)
        x_axis.grid(row=2, column=0, columnspan=48, sticky="s")

        # Create bars and labels for the new histogram
        for i in range(24):
            # Create the bar for Elm Avenue/Rabbit Road
            elm_bar_height = int(self.hour_counts_Elm[i] * scale)
            elm_bar = tk.Frame(self.graph_frame, bg="blue", width=20, height=elm_bar_height, borderwidth=2, relief='solid')
            elm_bar.grid(row=1, column=2 * i, sticky="s", padx=(5, 0))

            # Create the bar for Hanley Highway/Westway
            han_bar_height = int(self.hour_counts_Han[i] * scale)
            han_bar = tk.Frame(self.graph_frame, bg="red", width=20, height=han_bar_height, borderwidth=2, relief='solid')
            han_bar.grid(row=1, column=2 * i + 1, sticky="s", padx=(0, 5))

            # Add counts above the bars
            elm_count_label = tk.Label(self.graph_frame, text=str(self.hour_counts_Elm[i]), font=("Arial", 10))
            elm_count_label.grid(row=1, column=2 * i, sticky="s", pady=(0, elm_bar_height + 1))
            han_count_label = tk.Label(self.graph_frame, text=str(self.hour_counts_Han[i]), font=("Arial", 10))
            han_count_label.grid(row=1, column=2 * i + 1, sticky="s", pady=(0, han_bar_height + 1))

            # Add hour labels below bars
            hour_label = tk.Label(self.graph_frame, text=f"{i:02}", font=("Arial", 8))
            hour_label.grid(row=3, column=2 * i, columnspan=2, pady=(5, 0))


#Task-D
#This define function for allow a staff member select new data set (CSV) for a different date
def ask_again():

    while True:
            
        # User input
        user_input = input("Do you want to select another data file for a different date? Y/N > ").lower()
            
        # Checking for valid input
        if user_input == "y":
                
            main()
            HistogramApp()
                
                
            
        elif user_input == "n":

            print("End of run")

            break

        else:
            print('Please enter “Y” or “N”')

#Call the histogram(tkinter GUI)After task a,b,c is fineshed
HistogramApp()
#Check whether user wants to run the program or terminate
ask_again()
