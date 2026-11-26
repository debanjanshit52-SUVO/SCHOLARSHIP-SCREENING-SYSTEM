from datetime import datetime

students = []


def prompt_non_empty(prompt_text):
    """Prompt until a non-empty string is entered."""
    while True:
        value = input(prompt_text).strip()
        if value != "":
            return value
        print("Input cannot be empty. Please try again.")


def prompt_int(prompt_text, min_val=None, max_val=None):
    """Prompt until a valid integer within optional bounds is entered."""
    while True:
        raw = input(prompt_text).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if min_val is not None and value < min_val:
            print(f"Value must be at least {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"Value must be at most {max_val}.")
            continue
        return value


def prompt_float(prompt_text, min_val=None, max_val=None):
    """Prompt until a valid float within optional bounds is entered."""
    while True:
        raw = input(prompt_text).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if min_val is not None and value < min_val:
            print(f"Value must be at least {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"Value must be at most {max_val}.")
            continue
        return value


def prompt_choice(prompt_text, valid_options):
    """Prompt until a valid option (case-insensitive) is entered."""
    options_map = {opt.lower(): opt for opt in valid_options}
    label = "/".join(valid_options)
    while True:
        choice = input(f"{prompt_text} ({label}): ").strip().lower()
        if choice in options_map:
            return options_map[choice]
        print(f"Please enter one of: {label}.")


def add_student():
    """Collect a student's application details manually and add to students."""
    print("\n---------------- ADD STUDENT APPLICATION ----------------")

    while True:
        student_id = prompt_non_empty("Enter Student ID (e.g., AUBC24001): ").upper()
        duplicate = False
        for item in students:
            if item["student_id"].upper() == student_id:
                duplicate = True
                break
        if duplicate:
            print("Student ID already exists. Please enter a unique ID.")
        else:
            break

    name = prompt_non_empty("Enter Student Name: ").title()
    programme = prompt_non_empty("Enter Programme (e.g., B.Com, BCA, BBA): ")
    semester = prompt_int("Enter Semester (1-12): ", 1, 12)
    cgpa = round(prompt_float("Enter CGPA (0.00-10.00): ", 0.0, 10.0), 2)
    attendance = prompt_int("Enter Attendance % (0-100): ", 0, 100)
    family_income = prompt_int("Enter Annual Family Income (Rs.): ", 0, None)
    backlogs = prompt_int("Enter Number of Backlogs: ", 0, None)
    category = prompt_non_empty("Enter Category (e.g., General, OBC, SC, ST): ")
    extracurricular = prompt_choice("Extracurricular Achievement", ["Yes", "No"])
    first_generation = prompt_choice("First Generation Learner", ["Yes", "No"])
    disability = prompt_choice("Disability Status", ["Yes", "No"])
    enrollment = prompt_choice("Enrollment Status", ["Active", "Inactive"])
    previous_scholarship = prompt_choice("Previous Scholarship", ["Yes", "No"])

    new_student = {
        "student_id": student_id,
        "name": name,
        "programme": programme,
        "semester": semester,
        "cgpa": cgpa,
        "attendance": attendance,
        "family_income": family_income,
        "backlogs": backlogs,
        "category": category,
        "extracurricular": extracurricular,
        "first_generation": first_generation,
        "disability": disability,
        "enrollment": enrollment,
        "previous_scholarship": previous_scholarship
    }

    if not validate_student(new_student):
        print("Entered student data is invalid. Application not saved.")
        return

    students.append(new_student)
    print(f"\nApplication for {name} ({student_id}) saved successfully.")

    screen_now = prompt_choice("Screen this student now?", ["Yes", "No"])
    if screen_now == "Yes":
        print("\nStudent:", new_student["name"])
        generate_explanation(new_student)


def add_multiple_students():
    """Add multiple student records manually in one session."""
    count = prompt_int("\nHow many student applications do you want to enter? ", 1, None)
    for index in range(1, count + 1):
        print(f"\n--- Student {index} of {count} ---")
        add_student()


def display_students():
    """Display all stored scholarship applications."""
    if len(students) == 0:
        print("\nNo applications are available.")
        return

    print("\n---------------- STUDENT APPLICATIONS ----------------")
    for student in students:
        print(
            student["student_id"], "|",
            student["name"], "|",
            student["programme"], "| Semester:", student["semester"],
            "| CGPA:", student["cgpa"], "| Attendance:", str(student["attendance"]) + "%"
        )


def validate_student(student):
    """Validate whether the student's data is within acceptable ranges."""
    if student["student_id"].strip() == "":
        return False
    if student["name"].strip() == "":
        return False
    if student["programme"].strip() == "":
        return False
    if not (1 <= student["semester"] <= 12):
        return False
    if not (0 <= student["cgpa"] <= 10):
        return False
    if not (0 <= student["attendance"] <= 100):
        return False
    if student["family_income"] < 0 or student["backlogs"] < 0:
        return False

    yes_no_fields = (
        "extracurricular", "first_generation",
        "disability", "previous_scholarship"
    )
    for field in yes_no_fields:
        if student[field].strip().title() not in ("Yes", "No"):
            return False

    if student["enrollment"].strip().title() not in ("Active", "Inactive"):
        return False

    return True


def check_academic_eligibility(student):
    """Minimum CGPA requirement: >= 7.00."""
    return student["cgpa"] >= 7.00


def check_attendance_eligibility(student):
    """Minimum attendance requirement: >= 75%."""
    return student["attendance"] >= 75


def check_income_eligibility(student):
    """Annual family income requirement: <= Rs. 5,00,000."""
    return student["family_income"] <= 500000


def check_backlog_eligibility(student):
    """Backlog requirement: <= 1."""
    return student["backlogs"] <= 1


def check_enrollment(student):
    """Enrollment status requirement: Active."""
    return student["enrollment"].strip().lower() == "active"


def calculate_score(student):
    """
    Calculate a ranking score out of 100.
    CGPA: 40, Attendance: 25, Income: 15,
    Backlogs: 10, Extracurricular: 5, Special consideration: 5.
    """
    score = 0.0
    score += (student["cgpa"] / 10.0) * 40.0
    score += (student["attendance"] / 100.0) * 25.0

    if student["family_income"] <= 500000:
        score += 15.0
    elif student["family_income"] <= 600000:
        score += 7.0

    if student["backlogs"] == 0:
        score += 10.0
    elif student["backlogs"] == 1:
        score += 5.0

    if student["extracurricular"].strip().lower() == "yes":
        score += 5.0

    if (student["first_generation"].strip().lower() == "yes"
            or student["disability"].strip().lower() == "yes"):
        score += 5.0

    return round(score, 2)


def calculate_eligibility(student):
    """Evaluate mandatory and additional rules and return (status, score)."""
    academic = check_academic_eligibility(student)
    attendance = check_attendance_eligibility(student)
    income = check_income_eligibility(student)
    backlog = check_backlog_eligibility(student)
    enrollment = check_enrollment(student)

    mandatory_pass = academic and attendance and income and backlog and enrollment
    other_mandatory_pass = attendance and income and backlog and enrollment

    if mandatory_pass:
        if student["cgpa"] >= 8.50 and student["attendance"] >= 85:
            status = "Highly Eligible"
        else:
            status = "Eligible"
    elif 6.75 <= student["cgpa"] < 7.00 and other_mandatory_pass:
        status = "Conditionally Eligible"
    else:
        status = "Not Eligible"

    return status, calculate_score(student)


def generate_explanation(student):
    """Print a structured explanation of conditions met, unmet, and final status."""
    checks = [
        ("Academic Requirement (CGPA >= 7.00)", check_academic_eligibility(student)),
        ("Attendance Requirement (>= 75%)", check_attendance_eligibility(student)),
        ("Income Requirement (<= Rs. 5,00,000)", check_income_eligibility(student)),
        ("Backlog Requirement (<= 1)", check_backlog_eligibility(student)),
        ("Enrollment Requirement (Active)", check_enrollment(student))
    ]

    print("\nMandatory Eligibility Checks:")
    for label, passed in checks:
        outcome = "PASS" if passed else "FAIL"
        print(f"  {label:<38} -> {outcome}")

    print("\nAdditional Considerations:")
    print("  Merit Condition (CGPA >= 8.50):",
          "YES" if student["cgpa"] >= 8.50 else "NO")
    print("  High Attendance Condition (>= 90%):",
          "YES" if student["attendance"] >= 90 else "NO")
    print("  Extracurricular Achievement:",
          "YES" if student["extracurricular"].strip().lower() == "yes" else "NO")
    special = (
        student["first_generation"].strip().lower() == "yes"
        or student["disability"].strip().lower() == "yes"
    )
    print("  Special Consideration (First-Gen / Disability):",
          "YES" if special else "NO")
    print("  Category:", student["category"])
    print("  Previous Scholarship:", student["previous_scholarship"])

    status, score = calculate_eligibility(student)
    print("\nDecision Summary:")
    if status == "Highly Eligible":
        print("  Reason: All mandatory conditions met along with CGPA >= 8.50 and attendance >= 85%.")
    elif status == "Eligible":
        print("  Reason: All mandatory conditions met; does not meet all Highly Eligible thresholds.")
    elif status == "Conditionally Eligible":
        print("  Reason: CGPA is between 6.75 and 6.99 while all other mandatory conditions are met.")
    else:
        print("  Reason: One or more mandatory conditions were not satisfied.")

    print("  Final Status:", status)
    print("  Eligibility Score:", score, "/ 100")
    return status, score


def screen_individual_student():
    student_id = input("\nEnter Student ID to screen: ").strip().upper()
    target = None

    for student in students:
        if student["student_id"].upper() == student_id:
            target = student
            break

    if target is None:
        print("Student not found.")
        return

    if not validate_student(target):
        print("Student record has invalid values.")
        return

    print("\nStudent:", target["name"], f"({target['student_id']})")
    generate_explanation(target)


def screen_all_students():
    if len(students) == 0:
        print("\nNo applications are available.")
        return

    print("\n---------------- SCREENING RESULTS ----------------")
    for student in students:
        if validate_student(student):
            status, score = calculate_eligibility(student)
            print(f"{student['student_id']} - {student['name']} | {status} | Score: {score}/100")
        else:
            print(f"{student['student_id']} - {student['name']} | Invalid data")


def search_student():
    search_id = input("\nEnter Student ID to search: ").strip().upper()
    for student in students:
        if student["student_id"].upper() == search_id:
            print("\n---------------- STUDENT DETAILS ----------------")
            print("Student ID:", student["student_id"])
            print("Name:", student["name"])
            print("Programme:", student["programme"])
            print("Semester:", student["semester"])
            print("CGPA:", student["cgpa"])
            print("Attendance:", str(student["attendance"]) + "%")
            print("Family Income: Rs.", student["family_income"])
            print("Backlogs:", student["backlogs"])
            print("Category:", student["category"])
            print("Extracurricular Achievement:", student["extracurricular"])
            print("First Generation Learner:", student["first_generation"])
            print("Disability Status:", student["disability"])
            print("Enrollment Status:", student["enrollment"])
            print("Previous Scholarship:", student["previous_scholarship"])
            return

    print("Student not found.")


def display_eligible_students():
    print("\n---------------- ELIGIBLE STUDENTS ----------------")
    found = False
    for student in students:
        if validate_student(student):
            status, score = calculate_eligibility(student)
            if status in ("Highly Eligible", "Eligible"):
                print(f"{student['student_id']} - {student['name']} | {status} | Score: {score}")
                found = True

    if not found:
        print("No eligible students found.")


def display_highly_eligible_students():
    print("\n------------- HIGHLY ELIGIBLE STUDENTS -------------")
    found = False
    for student in students:
        if validate_student(student):
            status, score = calculate_eligibility(student)
            if status == "Highly Eligible":
                print(f"{student['student_id']} - {student['name']} | Score: {score}")
                found = True

    if not found:
        print("No highly eligible students found.")


def rank_eligible_students():
    eligible_list = []
    for student in students:
        if validate_student(student):
            status, score = calculate_eligibility(student)
            if status in ("Highly Eligible", "Eligible"):
                eligible_list.append((student["name"], student["student_id"], status, score))

    eligible_list.sort(key=lambda item: item[3], reverse=True)

    print("\n---------------- RANKING ----------------")
    if len(eligible_list) == 0:
        print("No eligible students to rank.")
        return

    for rank, item in enumerate(eligible_list, start=1):
        print(f"{rank}. {item[0]} | {item[1]} | {item[2]} | Score: {item[3]}")


def generate_report(student_records):
    """Generate a consolidated screening report with timestamp."""
    total = len(student_records)
    highly = 0
    eligible = 0
    conditional = 0
    not_eligible = 0
    invalid = 0

    for student in student_records:
        if not validate_student(student):
            invalid += 1
        else:
            status, _ = calculate_eligibility(student)
            if status == "Highly Eligible":
                highly += 1
            elif status == "Eligible":
                eligible += 1
            elif status == "Conditionally Eligible":
                conditional += 1
            else:
                not_eligible += 1

    print("\n============== SCHOLARSHIP SCREENING REPORT ==============")
    print("Generated on:", datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
    print("Total applications:", total)
    print("Highly Eligible:", highly)
    print("Eligible:", eligible)
    print("Conditionally Eligible:", conditional)
    print("Not Eligible:", not_eligible)
    print("Invalid applications:", invalid)
    print("===========================================================")


def display_date_time():
    now = datetime.now()
    print("\nScreening Date:", now.strftime("%d-%m-%Y"))
    print("Screening Time:", now.strftime("%I:%M:%S %p"))


def main():
    while True:
        print("\n====================================================")
        print("       SCHOLARSHIP ELIGIBILITY SCREENING SYSTEM")
        print("====================================================")
        print("1. Add Student Application")
        print("2. Add Multiple Student Applications")
        print("3. Display All Applications")
        print("4. Screen Individual Student")
        print("5. Screen All Students")
        print("6. Search Student")
        print("7. Display Eligible Students")
        print("8. Display Highly Eligible Students")
        print("9. Rank Eligible Students")
        print("10. Display Scholarship Summary")
        print("11. Display Screening Date and Time")
        print("12. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            add_multiple_students()
        elif choice == "3":
            display_students()
        elif choice == "4":
            screen_individual_student()
        elif choice == "5":
            screen_all_students()
        elif choice == "6":
            search_student()
        elif choice == "7":
            display_eligible_students()
        elif choice == "8":
            display_highly_eligible_students()
        elif choice == "9":
            rank_eligible_students()
        elif choice == "10":
            generate_report(students)
        elif choice == "11":
            display_date_time()
        elif choice == "12":
            print("Thank you for using the Scholarship Screening System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 12.")


if __name__ == "__main__":
    main()