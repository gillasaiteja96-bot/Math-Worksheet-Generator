
import streamlit as st
import random

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Math Worksheet Generator",
    page_icon="🧮",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
    .main-title {
        font-size: 34px;
        font-weight: 800;
        text-align: center;
        color: #4F46E5;
        margin-bottom: 0px;
    }

    .sub-title {
        text-align: center;
        color: gray;
        margin-bottom: 25px;
    }

    .question-card {
        background-color: var(--secondary-background-color);
        padding: 15px 10px;
        border-radius: 10px;
        border: 1px solid var(--border-color);
        text-align: center;
        min-height: 65px;
        margin-bottom: 8px;
        font-size: 19px;
    }

    .answer {
        color: #16A34A;
        font-weight: bold;
        margin-left: 8px;
    }

    .section-title {
        font-size: 23px;
        font-weight: bold;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    @media print {
        [data-testid="stSidebar"] {
            display: none;
        }
        header, footer {
            display: none;
        }
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------
st.markdown(
    '<div class="main-title">🧮 Math Worksheet Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Create unlimited arithmetic practice worksheets</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# OPERATOR DETAILS
# --------------------------------------------------
OPERATORS = {
    "Addition (+)": "+",
    "Subtraction (-)": "-",
    "Multiplication (×)": "*",
    "Division (÷)": "/"
}


# --------------------------------------------------
# DIFFICULTY SETTINGS
# --------------------------------------------------
def get_ranges(level):

    ranges = {
        "Easy": {
            "number": (1, 20),
            "multiply": (1, 10),
            "divide": (1, 10)
        },

        "Medium": {
            "number": (10, 100),
            "multiply": (2, 20),
            "divide": (2, 20)
        },

        "Hard": {
            "number": (100, 999),
            "multiply": (10, 99),
            "divide": (10, 99)
        }
    }

    return ranges[level]


# --------------------------------------------------
# GENERATE QUESTIONS AND ANSWERS
# --------------------------------------------------

# def generate_question(operator, level):

#     settings = get_ranges(level)

#     if operator in ["+", "-"]:

#         low, high = settings["number"]

#         a = random.randint(low, high)
#         b = random.randint(low, high)

#         # Avoid negative subtraction answers
#         if operator == "-" and a < b:
#             a, b = b, a

#         if operator == "+":
#             answer = a + b

#         else:
#             answer = a - b

#     elif operator == "*":

#         low, high = settings["multiply"]

#         a = random.randint(low, high)
#         b = random.randint(low, high)

#         answer = a * b

#     else:

#         # Generate division questions with whole-number answers
#         low, high = settings["divide"]

#         b = random.randint(low, high)
#         answer = random.randint(low, high)

#         a = b * answer

#     question = f"{a} {operator} {b}"

#     return question, answer

def generate_question(operator, level):

    settings = get_ranges(level)

    if operator in ["+", "-"]:

        low, high = settings["number"]

        a = random.randint(low, high)
        b = random.randint(low, high)

        if operator == "+":
            answer = a + b
        else:
            # Negative answers are allowed
            answer = a - b

    elif operator == "*":

        low, high = settings["multiply"]

        a = random.randint(low, high)
        b = random.randint(low, high)

        answer = a * b

    else:

        # Decimal division is allowed
        low, high = settings["divide"]

        a = random.randint(low, high * 10)
        b = random.randint(low, high)

        answer = round(a / b, 2)

    question = f"{a} {operator} {b}"

    return question, answer


# --------------------------------------------------
# CREATE WORKSHEET
# --------------------------------------------------
def create_worksheet(mode, level, selected_operators, count):

    worksheet = []

    if mode == "Single Operator":

        operator = OPERATORS[selected_operators[0]]

        questions = []

        for i in range(count):

            q, ans = generate_question(operator, level)

            questions.append({
                "number": i + 1,
                "question": q,
                "answer": ans
            })

        worksheet.append({
            "title": selected_operators[0],
            "questions": questions
        })

    elif mode == "All Operators (Sequential)":

        for operator_name, operator in OPERATORS.items():

            questions = []

            for i in range(count):

                q, ans = generate_question(operator, level)

                questions.append({
                    "number": i + 1,
                    "question": q,
                    "answer": ans
                })

            worksheet.append({
                "title": operator_name,
                "questions": questions
            })

    else:

        questions = []

        operator_symbols = [
            OPERATORS[name] for name in selected_operators
        ]

        for i in range(count):

            operator = random.choice(operator_symbols)

            q, ans = generate_question(operator, level)

            questions.append({
                "number": i + 1,
                "question": q,
                "answer": ans
            })

        random.shuffle(questions)

        # Reassign question numbers after shuffling
        for i, item in enumerate(questions):
            item["number"] = i + 1

        worksheet.append({
            "title": "Mixed Operations",
            "questions": questions
        })

    return worksheet


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------
st.sidebar.title("⚙️ Worksheet Settings")

st.sidebar.subheader("1. Worksheet Mode")

mode = st.sidebar.selectbox(
    "Choose worksheet type",
    [
        "Single Operator",
        "All Operators (Sequential)",
        "Mixed Operators"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("2. Difficulty")

level = st.sidebar.selectbox(
    "Select difficulty level",
    ["Easy", "Medium", "Hard"],
    index=0
)

st.sidebar.divider()

st.sidebar.subheader("3. Operators")

if mode == "Single Operator":

    selected_operators = [
        st.sidebar.selectbox(
            "Select operator",
            list(OPERATORS.keys())
        )
    ]

elif mode == "All Operators (Sequential)":

    selected_operators = list(OPERATORS.keys())

    st.sidebar.info(
        "All four operators will be generated separately."
    )

else:

    selected_operators = st.sidebar.multiselect(
        "Select operators",
        list(OPERATORS.keys()),
        default=list(OPERATORS.keys())
    )

st.sidebar.divider()

st.sidebar.subheader("4. Number of Questions")

if mode == "All Operators (Sequential)":

    count = st.sidebar.number_input(
        "Questions per operator",
        min_value=1,
        max_value=100,
        value=10,
        step=1
    )

    st.sidebar.caption(
        f"Total questions: {count * 4}"
    )

else:

    count = st.sidebar.number_input(
        "Total questions",
        min_value=1,
        max_value=200,
        value=20,
        step=1
    )

st.sidebar.divider()

st.sidebar.subheader("5. Worksheet Layout")

questions_per_row = st.sidebar.select_slider(
    "Questions per line",
    options=[1, 2, 3, 4, 5],
    value=3
)


# --------------------------------------------------
# MAIN PAGE CONTROLS
# # --------------------------------------------------

# col1, col2 = st.columns([3, 1])

# with col1:
#     st.markdown("### 📝 Your Worksheet")

# with col2:
#     show_answers = st.checkbox(
#         "👁️ Show Answers",
#         value=False
#     )

st.markdown("### 📝 Your Worksheet")

st.markdown("#### Answer Visibility")

show_answers = st.checkbox(
    "Show Answers to Students",
    value=st.session_state.get("show_answers", False),
    key="show_answers",
    help="Check to reveal answers. Uncheck to hide them."
)

st.divider()

# st.markdown("### 📝 Your Worksheet")

# if "show_answers" not in st.session_state:
#     st.session_state.show_answers = False

# if st.button(
#     "🙈 Hide Answers" if st.session_state.show_answers
#     else "👁️ Show Answers",
#     use_container_width=True,
#     type="primary"
# ):
#     st.session_state.show_answers = not st.session_state.show_answers

# show_answers = st.session_state.show_answers

# --------------------------------------------------
# GENERATE BUTTON
# --------------------------------------------------
if st.button(
    "✨ Generate New Worksheet",
    type="primary",
    use_container_width=True
):

    if not selected_operators:

        st.warning("Please select at least one operator.")

    else:

        st.session_state.worksheet = create_worksheet(
            mode,
            level,
            selected_operators,
            count
        )

        st.session_state.generated = True


# --------------------------------------------------
# DISPLAY WORKSHEET
# --------------------------------------------------
if st.session_state.get("generated", False):

    worksheet = st.session_state.worksheet

    total_questions = sum(
        len(section["questions"])
        for section in worksheet
    )

    st.success(
        f"Worksheet generated successfully! "
        f"Total questions: {total_questions}"
    )

    for section_index, section in enumerate(worksheet):

        st.markdown(
            f'<div class="section-title">'
            f'{section["title"]}'
            f'</div>',
            unsafe_allow_html=True
        )

        questions = section["questions"]

        # Display multiple questions in each row
        for start in range(0, len(questions), questions_per_row):

            row_questions = questions[
                start:start + questions_per_row
            ]

            columns = st.columns(questions_per_row)

            for col, item in zip(columns, row_questions):

                with col:

                    question_text = (
                        f'{item["number"]}) '
                        f'{item["question"]} = '
                    )
                    if show_answers:
                    
                        st.markdown(
                            f"""
                            <div class="question-card">
                                {question_text}
                                <span class="answer">
                                    {item["answer"]}
                                </span>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    
                    else:
                    
                        st.markdown(
                            f"""
                            <div class="question-card">
                                {question_text}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    if show_answers:

                    #     st.markdown(
                    #         f'''
                    #         <div class="question-card">
                    #             {question_text}
                    #             <span class="answer">
                    #                 {item["answer"]}
                    #             </span>
                    #         </div>
                    #         ''',
                    #         unsafe_allow_html=True
                    #     )

                    # else:

                    #     st.markdown(
                    #         f'''
                    #         <div class="question-card">
                    #             {question_text}
                    #         </div>
                    #         ''',
                    #         unsafe_allow_html=True
                    #     )

            st.divider()

    st.caption(
        "💡 Tip: Keep answers hidden while students are solving "
        "the worksheet. Enable Show Answers when checking."
    )

else:

    st.info(
        "Configure your worksheet settings from the sidebar "
        "and click Generate New Worksheet."
    )

    st.markdown("### 🎯 Available Operations")

    st.markdown("""
    - ➕ Addition
    - ➖ Subtraction
    - ✖️ Multiplication
    - ➗ Division
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.divider()

st.markdown(
    "<center>Made for effective mathematics practice 📚</center>",
    unsafe_allow_html=True
)
