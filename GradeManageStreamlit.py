# ==========================================================
# WEEK 1 - DAY 4: STREAMLIT STUDENT GRADE MANAGER
# ==========================================================

# KEY FUNCTIONALITIES USED
#
# 1. Streamlit UI
# 2. Text Input and Number Input
# 3. Forms and Buttons
# 4. Session State - Store student information
# 5. Data Display - Show students in a table
# 6. Metrics - Average, Highest and Lowest marks
# 7. Conditional Display - Show results when requested


# ---------------------------------------------------------------------
# SECTION 1: IMPORT STREAMLIT
# ---------------------------------------------------------------------

import streamlit as st


# ---------------------------------------------------------------------
# SECTION 2: PAGE CONFIGURATION
# ---------------------------------------------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)


# ---------------------------------------------------------------------
# SECTION 3: GRADE CALCULATION
# ---------------------------------------------------------------------

def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# ---------------------------------------------------------------------
# SECTION 4: INITIALIZE SESSION STATE
# ---------------------------------------------------------------------

# Store student information between Streamlit reruns.

if "students" not in st.session_state:
    st.session_state.students = []

# Control whether the results sections should be displayed.

if "show_performance" not in st.session_state:
    st.session_state.show_performance = False

if "show_results" not in st.session_state:
    st.session_state.show_results = False


# ---------------------------------------------------------------------
# SECTION 5: APPLICATION HEADER
# ---------------------------------------------------------------------

st.title("🎓 Student Grade Manager")

st.write("Add students, calculate grades and monitor class performance.")

st.divider()


# ---------------------------------------------------------------------
# SECTION 6: GRADING SCALE
# ---------------------------------------------------------------------

st.sidebar.title("📊 Grading Scale")

st.sidebar.write("A : 90 - 100")
st.sidebar.write("B : 80 - 89")
st.sidebar.write("C : 70 - 79")
st.sidebar.write("D : 60 - 69")
st.sidebar.write("E : Below 60")

st.sidebar.divider()

st.sidebar.info("Enter marks between 0 and 100.")


# ---------------------------------------------------------------------
# SECTION 7: ADD STUDENT FORM
# ---------------------------------------------------------------------

st.subheader("➕ Add New Student")

# clear_on_submit=True clears the input fields after submission.

with st.form("student_form", clear_on_submit=True):

    column1, column2 = st.columns(2)

    with column1:
        student_name = st.text_input("Student Name")

    with column2:
        student_mark = st.number_input(
            "Student Mark",
            min_value=0,
            max_value=100,
            value=0,
            step=1
        )

    submit_button = st.form_submit_button(
        "➕ Add Student",
        use_container_width=True
    )


# ---------------------------------------------------------------------
# SECTION 8: PROCESS STUDENT DETAILS
# ---------------------------------------------------------------------

if submit_button:

    if student_name.strip() == "":

        st.error("Please enter the student name.")

    else:

        student = {
            "name": student_name.strip(),
            "mark": student_mark,
            "grade": get_grade(student_mark)
        }

        st.session_state.students.append(student)

        # Hide previously displayed results after adding a student.

        st.session_state.show_performance = False
        st.session_state.show_results = False

        st.success("Student added successfully!")


st.divider()


# ---------------------------------------------------------------------
# SECTION 9: DISPLAY BUTTONS
# ---------------------------------------------------------------------

st.subheader("📋 View Class Information")

column1, column2 = st.columns(2)

with column1:

    if st.button("📈 Show Class Performance", use_container_width=True):

        st.session_state.show_performance = True

with column2:

    if st.button("👨‍🎓 Show Student Results", use_container_width=True):

        st.session_state.show_results = True


# ---------------------------------------------------------------------
# SECTION 10: CLASS PERFORMANCE
# ---------------------------------------------------------------------

if st.session_state.show_performance:

    st.divider()

    st.subheader("📈 Class Performance")

    if len(st.session_state.students) > 0:

        marks = []

        for student in st.session_state.students:
            marks.append(student["mark"])

        average_mark = sum(marks) / len(marks)

        highest_mark = max(marks)

        lowest_mark = min(marks)

        column1, column2, column3 = st.columns(3)

        with column1:
            st.metric("Class Average", round(average_mark, 1))

        with column2:
            st.metric("Highest Mark", highest_mark)

        with column3:
            st.metric("Lowest Mark", lowest_mark)

    else:

        st.info("Please add students first.")


# ---------------------------------------------------------------------
# SECTION 11: DISPLAY STUDENT RESULTS
# ---------------------------------------------------------------------

if st.session_state.show_results:

    st.divider()

    st.subheader("👨‍🎓 Student Results")

    if len(st.session_state.students) > 0:

        st.write("Total Students:", len(st.session_state.students))

        st.dataframe(
            st.session_state.students,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Please add students first.")


# ---------------------------------------------------------------------
# END OF APPLICATION
# ---------------------------------------------------------------------