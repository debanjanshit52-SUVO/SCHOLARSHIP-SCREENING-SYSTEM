# Scholarship Eligibility Screening System

## Overview

The **Scholarship Eligibility Screening System** is a Python-based console application designed to evaluate student scholarship applications based on academic performance, attendance, family income, backlogs, and other eligibility criteria.

The system automates the screening process, calculates eligibility scores, categorizes applicants, and generates a consolidated scholarship screening report.

## Features

- **Student Registration:** Add individual or multiple student applications.
- **Input Validation:** Validate student information and prevent duplicate student IDs.
- **Eligibility Screening:** Evaluate applications based on predefined scholarship criteria.
- **Eligibility Classification:** Categorize students as Highly Eligible, Eligible, Conditionally Eligible, or Not Eligible.
- **Eligibility Scoring:** Calculate a score out of 100 based on multiple parameters.
- **Student Search:** Search and view individual student records.
- **Application Management:** Display all registered student applications.
- **Student Ranking:** Rank eligible students according to their screening scores.
- **Screening Reports:** Generate a summary of scholarship application results.
- **Date and Time:** Display the current screening date and time.

## Eligibility Criteria

| Parameter | Requirement |
|---|---|
| Minimum CGPA | 7.00 |
| Minimum Attendance | 75% |
| Maximum Annual Family Income | Rs. 5,00,000 |
| Maximum Backlogs | 1 |
| Enrollment Status | Active |

### Eligibility Categories

- **Highly Eligible:** Meets all mandatory requirements, with CGPA of at least 8.50 and attendance of at least 85%.
- **Eligible:** Meets all mandatory eligibility requirements.
- **Conditionally Eligible:** CGPA between 6.75 and 6.99, while meeting all other mandatory requirements.
- **Not Eligible:** Fails to satisfy the required eligibility conditions.

## Scoring System

The system calculates an eligibility score out of 100 using the following parameters:

| Parameter | Maximum Marks |
|---|---:|
| CGPA | 40 |
| Attendance | 25 |
| Family Income | 15 |
| Backlogs | 10 |
| Extracurricular Achievement | 5 |
| Special Consideration | 5 |
| **Total** | **100** |

Special consideration is awarded for first-generation learners or students with disabilities.

## Technologies Used

- **Programming Language:** Python
- **Library:** datetime (Python Standard Library)
- **Data Structure:** Lists and Dictionaries
- **Programming Concepts:** Functions, Conditional Statements, Loops, Input Validation, and Data Processing

## Installation and Execution

### Prerequisites

- Python 3.x installed on your system.
- A terminal or command-line interface.

### Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/your-repository.git
   ```

2. Navigate to the project directory:

   ```bash
   cd your-repository
   ```

3. Run the Python application:

   ```bash
   python SCHOLARSHIP_SCREENING_SYSTEM_DEBANJAN_SHIT_BWU_BCA_25_015.py
   ```

## Application Menu

The application provides the following menu-driven operations:

1. Add Student Application
2. Add Multiple Student Applications
3. Display All Applications
4. Screen Individual Student
5. Screen All Students
6. Search Student
7. Display Eligible Students
8. Display Highly Eligible Students
9. Rank Eligible Students
10. Display Scholarship Summary
11. Display Screening Date and Time
12. Exit

## Data Storage

Student records are maintained using Python lists and dictionaries during program execution.

**Note:** The application currently uses in-memory storage. All registered student records are lost when the program terminates.

## Author

**Debanjan Shit**

BCA (Hons.)  
Brainware University

## License

This project is developed for academic and educational purposes.
