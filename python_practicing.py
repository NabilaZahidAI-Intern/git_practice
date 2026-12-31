
# ==========================================
# STUDENT PERFORMANCE ANALYSIS SYSTEM
# ==========================================

# Import NumPy for calculations
import numpy as np

# Import Pandas to create a table (DataFrame)
import pandas as pd

# Import Matplotlib to create graphs
import matplotlib.pyplot as plt


# ==========================================
# STEP 1: TAKE STUDENT INFORMATION
# ==========================================

# Ask user how many students they want to enter
total_students = int(input("How many students do you want to enter? "))

# Create empty lists to store student information
student_ids = []
names = []
ages = []
math_marks = []
english_marks = []
science_marks = []


# Use for loop to take information of every student
for i in range(total_students):

    # Show student number (i + 1 because i starts from 0)
    print("\nEnter information for Student", i + 1)

    # Generate student ID automatically
    student_ids.append(i + 1)

    # Take student name from user
    name = input("Enter student name: ")
    names.append(name)

    # Take student age from user
    age = int(input("Enter student age: "))
    ages.append(age)

    # Take Math marks from user
    math = int(input("Enter Math marks: "))
    math_marks.append(math)

    # Take English marks from user
    english = int(input("Enter English marks: "))
    english_marks.append(english)

    # Take Science marks from user
    science = int(input("Enter Science marks: "))
    science_marks.append(science)


# ==========================================
# STEP 2: CREATE DATAFRAME
# ==========================================

# Create a dictionary to store all student information
data = {
    "Student_ID": student_ids,
    "Name": names,
    "Age": ages,
    "Math": math_marks,
    "English": english_marks,
    "Science": science_marks
}

# Convert dictionary into a Pandas DataFrame (table)
df = pd.DataFrame(data)

# Calculate total marks of every student
df["Total"] = df["Math"] + df["English"] + df["Science"]

# Calculate average marks of every student
df["Average"] = df["Total"] / 3

# Give Pass or Fail result using NumPy
# Average 50 or above means Pass
df["Result"] = np.where(df["Average"] >= 50, "Pass", "Fail")


# ==========================================
# STEP 3: DISPLAY STUDENT DATA
# ==========================================

# Function to display all student records
def display_data():

    # Print the complete DataFrame
    print("\nAll Student Records:")
    print(df.to_string(index=False))


# ==========================================
# STEP 4: DATASET INFORMATION
# ==========================================

# Function to show dataset information
def dataset_info():

    # Show number of rows and columns
    print("\nDataset Shape:")
    print(df.shape)

    # Show column names and data types
    print("\nDataset Information:")
    df.info()

    # Show average, minimum, maximum and other statistics
    print("\nDataset Statistics:")
    print(df.describe())


# ==========================================
# STEP 5: SUBJECT AVERAGES
# ==========================================

# Function to calculate average marks of subjects
def subject_averages():

    # Calculate average marks of each subject
    averages = df[["Math", "English", "Science"]].mean()

    # Display subject averages
    print("\nSubject Averages:")
    print(averages)

    # Use for loop to print each subject average
    for subject, average in averages.items():

        # Print subject name and average marks
        print(subject, "Average:", round(average, 2))


# ==========================================
# STEP 6: TOP STUDENTS
# ==========================================

# Function to find students with highest total marks
def top_students():

    # Select up to 10 students with highest total marks
    top = df.nlargest(10, "Total")

    # Display their names and marks
    print("\nTop Students:")
    print(top[["Name", "Total", "Average"]])


# ==========================================
# STEP 7: SEARCH STUDENT
# ==========================================

# Function to search a student by name
def search_student():

    # Ask user to enter a name
    name = input("Enter student name: ")

    # Search for the entered name in DataFrame
    result = df[df["Name"].str.lower() == name.lower()]

    # Check if student record exists
    if not result.empty:

        # Display student information
        print("\nStudent Found:")
        print(result.to_string(index=False))

    else:

        # Display message if student does not exist
        print("\nStudent Not Found!")


# ==========================================
# STEP 8: PASS AND FAIL ANALYSIS
# ==========================================

# Function to count Pass and Fail students
def result_analysis():

    # Count students who passed and failed
    results = df["Result"].value_counts()

    # Display result counts
    print("\nPass and Fail Students:")
    print(results)


# ==========================================
# STEP 9: HIGHEST AND LOWEST MARKS
# ==========================================

# Function to find highest and lowest total marks
def marks_analysis():

    # Find highest total marks
    highest = df["Total"].max()

    # Find lowest total marks
    lowest = df["Total"].min()

    # Display both values
    print("\nHighest Marks:", highest)
    print("Lowest Marks:", lowest)


# ==========================================
# STEP 10: CREATE GRAPHS
# ==========================================

# Function to show student performance graphs
def show_graphs():

    # Calculate average marks of all subjects
    averages = df[["Math", "English", "Science"]].mean()

    # Create a bar chart
    averages.plot(kind="bar", title="Subject Average Marks")

    # Add labels to the graph
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")

    # Display the bar chart
    plt.show()

    # Count Pass and Fail students
    results = df["Result"].value_counts()

    # Create a pie chart
    results.plot(kind="pie", autopct="%1.1f%%",
                 title="Pass and Fail Students")

    # Remove the extra y-axis label
    plt.ylabel("")

    # Display the pie chart
    plt.show()


# ==========================================
# STEP 11: MAIN MENU
# ==========================================

# Use while loop to keep the menu running
while True:

    # Display all menu options
    print("\n===== STUDENT PERFORMANCE SYSTEM =====")
    print("1. Display Student Data")
    print("2. Dataset Information")
    print("3. Subject Averages")
    print("4. Top Students")
    print("5. Search Student")
    print("6. Pass and Fail Analysis")
    print("7. Highest and Lowest Marks")
    print("8. Show Graphs")
    print("9. Exit")

    # Take user's choice
    choice = input("\nEnter your choice: ")

    # Check if user selects option 1
    if choice == "1":
        display_data()

    # Check if user selects option 2
    elif choice == "2":
        dataset_info()

    # Check if user selects option 3
    elif choice == "3":
        subject_averages()

    # Check if user selects option 4
    elif choice == "4":
        top_students()

    # Check if user selects option 5
    elif choice == "5":
        search_student()

    # Check if user selects option 6
    elif choice == "6":
        result_analysis()

    # Check if user selects option 7
    elif choice == "7":
        marks_analysis()

    # Check if user selects option 8
    elif choice == "8":
        show_graphs()

    # Check if user selects option 9
    elif choice == "9":

        # Print exit message
        print("Program Closed!")

        # Stop the while loop
        break

    # Run this part if user enters an invalid choice
    else:
        print("Invalid choice! Please try again.")
