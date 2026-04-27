from pyscript import document, display
import numpy as np

# suppress matplotlib font logs
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt

# dictionary is used instead of a list to store both the day name and absences together
attendance = {}

# saves the selected day and number of absences into the dictionary
def submit_attendance(e):
    day = document.getElementById('day').value
    absences = int(document.getElementById('absences').value)
    attendance[day] = absences

    document.getElementById('message').innerHTML = f"Saved: {day} — {absences} absence(s)"

# clears all saved data and resets the page back to its default state
def reset_attendance(e):
    attendance.clear()
    document.getElementById('message').innerHTML = "data has been reset"
    document.getElementById('graph').innerHTML = '<p id="graph-placeholder">press "show graph" to display the chart here</p>'

# creates and displays a line graph of the weekly absences using numpy and matplotlib
def show_graph(e):
    if len(attendance) == 0:
        document.getElementById('message').innerHTML = "no data submitted, please submit first"
        return

    days = list(attendance.keys())
    values = np.array(list(attendance.values()))

    plt.figure()
    plt.plot(days, values, marker='o')
    plt.title("weekly attendance (absences)")
    plt.xlabel("day")
    plt.ylabel("number of absences")
    plt.tight_layout()
    display(plt, target="graph")