import matplotlib.pyplot as plt
import numpy as np
from pyscript import display
from js import document

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
absence_counts = np.array([0, 0, 0, 0, 0])

def update_attendance(event):
    """
    Function to update the attendance data and refresh the graph. [cite: 16]
    """
    try:
        # values from the HTML input fields
        day_index = int(document.getElementById("day").value)
        count_str = document.getElementById("absences").value
        
        # so input is a valid number
        count = int(count_str) if count_str else 0
        
        # update array with the new absence count
        absence_counts[day_index] = count
        
        # clear the previous graph container to prevent stacking
        document.getElementById("graph-output").innerHTML = ""
        
        display_graph()
    except Exception as e:
        print(f"Error updating graph: {e}")

def display_graph():
    """
    Generates and displays the Matplotlib graph. [cite: 16]
    """
    # plot figure and axis
    fig, ax = plt.subplots(figsize=(6, 4))
    
    # data points and lines 
    ax.plot(days, absence_counts, marker='o', linestyle='-', color='#2b7fff')
    
    # Adding labels and title for clarity 
    ax.set_title("Weekly Attendance (Absences)", fontsize=14, fontweight='bold')
    ax.set_xlabel("Day of the Week")
    ax.set_ylabel("Number of Absences")
    
    # layout
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # y-axis start at 0 
    current_max = np.max(absence_counts)
    ax.set_ylim(0, max(10, current_max + 2))

    display(fig, target="graph-output")

# display the graph upon page load
display_graph()