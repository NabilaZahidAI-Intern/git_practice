
# ============================================================
#          STUDENT PERFORMANCE ANALYSIS SYSTEM
# ============================================================

# Import NumPy for mathematical calculations
import numpy as np # type: ignore

# Import Pandas for creating and analyzing student data
import pandas as pd # type: ignore

# Import Matplotlib for creating graphs
import matplotlib.pyplot as plt # type: ignore


# ============================================================
# STEP 1: COLLECT STUDENT INFORMATION
# ============================================================
555555
# Create an empty list to store all student records
students = []

# Ask the user how many students they want to enter
total_students = int(input("How many students do you want to enter? "))

# Use a for loop to collect information for each student
for i in range(total_students):

    # Display the student number
    print(f"\nEnter information for Student {i + 1}")

    # Take basic information from the user
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))

    # Take marks of three subjects
    math = int(input("Enter Math marks: "))
    english = int(input("Enter English marks: "))
    science = int(input("Enter Science marks: "))

    # Store one student's information in a dictionary
    student = {
        "Student_ID": i + 1,
        "Name": name,
        "Age": age,
        "Math": math,
        "English": english,
        "Science": science
    }

    # Add the student's dictionary to the students list
    students.append(student)


# ============================================================
# STEP 2: CREATE AND ANALYZE DATAFRAME
# ============================================================

# Convert the students list into a Pandas DataFrame
# A DataFrame stores data in rows and columns like a table
df = pd.DataFrame(students)

# Use NumPy to calculate the total marks of each student
df["Total"] = np.sum(
    df[["Math", "English", "Science"]].values, axis=1
)

# Use NumPy to calculate the average marks of each student
df["Average"] = np.mean(
    df[["Math", "English", "Science"]].values, axis=1
).round(2)

# Use np.where to assign Pass or Fail based on average marks
# Average of 50 or above means Pass; below 50 means Fail
df["Result"] = np.where(
    df["Average"] >= 50, "Pass", "Fail"
)


# ============================================================
# STEP 3: DISPLAY ALL STUDENT RECORDS
# ============================================================

# Define a function to display complete student information
def display_students():

    # Print a heading for student records
    print("\n" + "=" * 65)
    print("                 STUDENT RECORDS")
    print("=" * 65)

    # Display the complete DataFrame without row index
    print(df.to_string(index=False))


# ============================================================
# STEP 4: DISPLAY DATASET INFORMATION
# ============================================================

# Define a function to display basic information about the dataset
def dataset_information():

    # Print the section heading
    print("\n" + "=" * 65)
    print("                DATASET INFORMATION")
    print("=" * 65)

    # Display the total number of students (rows)
    print(f"Total Students       : {df.shape[0]}")

    # Display the total number of columns
    print(f"Total Columns        : {df.shape[1]}")

    # Count all missing values in the DataFrame
    print(f"Missing Values       : {df.isnull().sum().sum()}")

    # Calculate and display the class average
    print(f"Average Class Marks  : {df['Average'].mean():.2f}")

    # Find and display the highest student average
    print(f"Highest Average      : {df['Average'].max():.2f}")

    # Find and display the lowest student average
    print(f"Lowest Average       : {df['Average'].min():.2f}")

    # Display all column names using a for loop
    print("\nColumn Names:")

    for column in df.columns:
        print(f"- {column}")


# ============================================================
# STEP 5: CALCULATE SUBJECT AVERAGES
# ============================================================

# Define a function to calculate average marks in each subject
def subject_averages():

    # Print the section heading
    print("\n" + "=" * 65)
    print("                 SUBJECT AVERAGES")
    print("=" * 65)

    # Store subject names in a list
    subjects = ["Math", "English", "Science"]

    # Use a for loop to calculate the average of each subject
    for subject in subjects:

        # Calculate the average marks using Pandas mean()
        average = df[subject].mean()

        # Display the subject name and its average
        print(f"{subject:<15}: {average:.2f}")


# ============================================================
# STEP 6: DISPLAY TOP STUDENTS
# ============================================================

# Define a function to find students with the highest averages
def top_students():

    # Print the section heading
    print("\n" + "=" * 65)
    print("                   TOP STUDENTS")
    print("=" * 65)

    # Sort students according to average marks in descending order
    # head(5) displays the first five students
    top = df.sort_values(
        by="Average", ascending=False
    ).head(5)

    # Display the top students with their results
    print(
        top[["Name", "Total", "Average", "Result"]]
        .to_string(index=False)
    )


# ============================================================
# STEP 7: SEARCH FOR A STUDENT
# ============================================================

# Define a function to search for a student by name
def search_student():

    # Print the section heading
    print("\n" + "=" * 65)
    print("                  SEARCH STUDENT")
    print("=" * 65)

    # Ask the user to enter the student's name
    search_name = input("Enter student name: ")

    # Search for the student without considering uppercase/lowercase
    result = df[
        df["Name"].str.lower() == search_name.lower()
    ]

    # Check whether the student exists in the DataFrame
    if not result.empty:

        # Display the student's complete record
        print("\nStudent Found:")
        print(result.to_string(index=False))

    else:

        # Display a message if the student does not exist
        print("\nStudent not found!")


# ============================================================
# STEP 8: PASS AND FAIL ANALYSIS
# ============================================================

# Define a function to analyze pass and fail students
def result_analysis():

    # Print the section heading
    print("\n" + "=" * 65)
    print("                PASS AND FAIL ANALYSIS")
    print("=" * 65)

    # Count the students who passed
    passed = (df["Result"] == "Pass").sum()

    # Count the students who failed
    failed = (df["Result"] == "Fail").sum()

    # Display total, passed and failed students
    print(f"Total Students : {len(df)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    # Compare passed and failed students using conditions
    if passed > failed:
        print("\nMost students passed!")

    elif failed > passed:
        print("\nMost students failed!")

    else:
        print("\nPass and fail numbers are equal.")


# ============================================================
# STEP 9: HIGHEST AND LOWEST MARKS
# ============================================================

# Define a function to find the highest and lowest marks
def marks_analysis():

    # Print the section heading
    print("\n" + "=" * 65)
    print("              HIGHEST AND LOWEST MARKS")
    print("=" * 65)

    # Store all subject names in a list
    subjects = ["Math", "English", "Science"]

    # Use a for loop to analyze each subject
    for subject in subjects:

        # Find the highest marks in the current subject
        highest = df[subject].max()

        # Find the lowest marks in the current subject
        lowest = df[subject].min()

        # Find the name of the student with the highest marks
        highest_student = df.loc[
            df[subject].idxmax(), "Name"
        ]

        # Find the name of the student with the lowest marks
        lowest_student = df.loc[
            df[subject].idxmin(), "Name"
        ]

        # Display the highest and lowest marks with student names
        print(f"\n{subject}:")
        print(f"Highest: {highest} ({highest_student})")
        print(f"Lowest : {lowest} ({lowest_student})")


# ============================================================
# STEP 10: DISPLAY GRAPHS
# ============================================================

# Define a function to visualize student performance
def show_graphs():

    # Store subject names in a list
    subjects = ["Math", "English", "Science"]

    # Calculate the average marks of each subject
    averages = [df[subject].mean() for subject in subjects]

    # Create a figure with a suitable size
    plt.figure(figsize=(12, 5))

    # Create the first graph for subject averages
    plt.subplot(1, 2, 1)

    # Draw a bar chart showing average marks in each subject
    plt.bar(subjects, averages)

    # Add title and axis labels to the first graph
    plt.title("Average Marks by Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")

    # Set the vertical axis from 0 to 100
    plt.ylim(0, 100)

    # Create the second graph for individual student performance
    plt.subplot(1, 2, 2)

    # Draw a bar chart showing each student's average marks
    plt.bar(df["Name"], df["Average"])

    # Add title and axis labels to the second graph
    plt.title("Student Performance")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    # Set the vertical axis from 0 to 100
    plt.ylim(0, 100)

    # Rotate student names to make them easier to read
    plt.xticks(rotation=30)

    # Adjust spacing between both graphs
    plt.tight_layout()

    # Display the graphs
    plt.show()


# ============================================================
# STEP 11: MAIN MENU
# ============================================================

# Use a while loop to keep displaying the menu until the user exits
while True:

    # Display the main menu heading
    print("\n" + "=" * 65)
    print("             STUDENT PERFORMANCE SYSTEM")
    print("=" * 65)

    # Display all available program options
    print("1. Display Student Data")
    print("2. Dataset Information")
    print("3. Subject Averages")
    print("4. Top Students")
    print("5. Search Student")
    print("6. Pass and Fail Analysis")
    print("7. Highest and Lowest Marks")
    print("8. Show Graphs")
    print("9. Exit")

    # Ask the user to select an option
    choice = input("\nEnter your choice (1-9): ")

    # Call the relevant function according to the user's choice
    if choice == "1":
        display_students()

    elif choice == "2":
        dataset_information()

    elif choice == "3":
        subject_averages()

    elif choice == "4":
        top_students()

    elif choice == "5":
        search_student()

    elif choice == "6":
        result_analysis()

    elif choice == "7":
        marks_analysis()

    elif choice == "8":
        show_graphs()

    # Stop the while loop when the user selects Exit
    elif choice == "9":
        print("\nThank you for using Student Performance System!")
        break

    # Handle an invalid menu choice
    else:
        print("\nInvalid choice! Please enter a number between 1 and 9.")
