
import streamlit as st
from html import escape

st.set_page_config(
    page_title="Student Enrollment Analysis",
    layout="centered"
)

# Website Design
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=Bodoni+Moda:ital,wght@1,400&display=swap');

.stApp {
    background-color: #30221B;
    color: #F4EFE5;
}

html, body, .stApp, h1, h2, h3, p,
label, input, textarea, button, summary {
    font-family: 'Playfair Display', Georgia, serif !important;
}

.stApp h1, .stApp h2, .stApp h3,
.stApp p, .stApp label {
    color: #F4EFE5 !important;
}

.block-container {
    width: 100%;
    max-width: 900px;
    margin: 0 auto;
    padding-top: 3rem;
    padding-bottom: 3rem;
    box-sizing: border-box;
}

[data-testid="stHeader"] {
    background-color: #30221B;
}

.main-title {
    text-align: center;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 42px;
    font-weight: 600;
    color: #F4EFE5;
    width: 100%;
    margin: 0 auto;
}

.subtitle {
    text-align: center;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 19px;
    color: #D8C3A5;
    margin-top: 2px;
}

hr {
    border-color: #79624E !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #F4EFE5 !important;
    color: #30221B !important;
    border: 1px solid #D8C3A5;
    border-radius: 5px;
    font-size: 19px !important;
}

.stTextInput input {
    font-family: 'Playfair Display', Georgia, serif !important;
}

.stTextArea textarea {
    font-family: 'Bodoni Moda', Didot, serif !important;
    font-style: italic !important;
    font-weight: 400 !important;
    font-variant-numeric: lining-nums;
    line-height: 1.5;
}

input::placeholder,
textarea::placeholder {
    font-family: 'Playfair Display', Georgia, serif !important;
    font-style: normal !important;
    color: #79624E !important;
    opacity: 1;
}

.stButton {
    margin-top: 20px;
}

.stButton > button {
    background-color: #D8C3A5 !important;
    color: #30221B !important;
    border: none;
    border-radius: 5px;
    width: 100%;
    padding: 12px;
}

.stButton > button p {
    color: #30221B !important;
    font-size: 21px !important;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #E6D5BE !important;
}

.results-title {
    text-align: center;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 32px;
    font-weight: 600;
    color: #F4EFE5;
}

.results-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
    margin-top: 18px;
}

.metric-box {
    background-color: #49362B;
    color: #F4EFE5;
    border-radius: 6px;
    padding: 19px 9px;
    text-align: center;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 18px;
    font-weight: 500;
    overflow-wrap: anywhere;
}

.common-box {
    grid-column: span 2;
}

.number {
    font-family: 'Bodoni Moda', Didot, serif !important;
    font-style: italic;
    font-weight: 400;
    font-size: 56px;
    font-variant-numeric: lining-nums;
    line-height: 1.3;
}

.total-box {
    background-color: #D8C3A5;
    color: #30221B;
    border-radius: 6px;
    text-align: center;
    padding: 20px;
    margin-top: 12px;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 24px;
    font-weight: 600;
}

.total-number {
    font-family: 'Bodoni Moda', Didot, serif !important;
    font-style: italic;
    font-weight: 400;
    font-size: 82px;
    line-height: 1.3;
    font-variant-numeric: lining-nums;
}

[data-testid="stExpander"] {
    background-color: #30221B !important;
    border: 1px solid #79624E !important;
    border-radius: 5px;
    color: #F4EFE5 !important;
}

[data-testid="stExpander"] summary {
    background-color: #30221B !important;
    color: #F4EFE5 !important;
}

[data-testid="stExpander"] summary:hover {
    background-color: #49362B !important;
}

[data-testid="stExpander"] summary p {
    font-size: 20px !important;
    color: #F4EFE5 !important;
}

.detail-title {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 18px;
    font-weight: 500;
    color: #F4EFE5;
    margin-top: 8px;
}

.detail-ids {
    font-family: 'Bodoni Moda', Didot, serif !important;
    font-style: italic;
    font-weight: 400;
    font-size: 19px;
    color: #D8C3A5;
    font-variant-numeric: lining-nums;
    margin-top: 5px;
    margin-bottom: 17px;
    overflow-wrap: anywhere;
}

/* Responsive Design for Mobile */

@media (max-width: 640px) {

    .block-container {
        width: 100%;
        padding-left: 16px;
        padding-right: 16px;
        padding-top: 3rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: clamp(24px, 7vw, 32px);
        text-align: center;
    }

    .subtitle {
        font-size: 16px;
        margin-top: 2px;
    }

    [data-testid="stHorizontalBlock"] {
        flex-wrap: nowrap !important;
        gap: 10px !important;
    }

    [data-testid="stColumn"] {
        flex: 1 1 0 !important;
        width: 0 !important;
        min-width: 0 !important;
    }

    .stTextInput,
    .stTextArea {
        min-width: 0 !important;
        width: 100% !important;
    }

    .stTextInput input {
        font-size: 16px !important;
    }

    .stTextArea textarea {
        font-size: 16px !important;
        line-height: 1.5;
    }

    .stButton {
        margin-top: 20px;
    }

    .stButton > button {
        padding: 10px 5px;
    }

    .stButton > button p {
        font-size: 16px !important;
    }

    .results-title {
        font-size: 26px;
    }

    .results-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 10px;
    }

    .metric-box {
        font-size: 16px;
        padding: 14px 8px;
    }

    .common-box {
        grid-column: span 2;
    }

    .number {
        font-size: 44px;
    }

    .total-box {
        font-size: 20px;
        padding: 18px;
    }

    .total-number {
        font-size: 64px;
    }

    .detail-title {
        font-size: 16px;
    }

    .detail-ids {
        font-size: 17px;
    }

    [data-testid="stExpander"] summary p {
        font-size: 18px !important;
    }
}

</style>
""", unsafe_allow_html=True)

# Website Header
st.markdown("""
<div class="main-title">
    Enrollment Analysis
</div>

<div class="subtitle">
    University Registration
</div>
""", unsafe_allow_html=True)

st.divider()

# 1. Input
col1, col2 = st.columns(2)

with col1:

    course_a = st.text_input(
        "Course A",
        placeholder="Enter Course Name",
        label_visibility="collapsed"
    )

    input_a = st.text_area(
        "Student IDs A",
        placeholder="Enter Student IDs",
        height=160,
        label_visibility="collapsed"
    )

with col2:

    course_b = st.text_input(
        "Course B",
        placeholder="Enter Course Name",
        label_visibility="collapsed"
    )

    input_b = st.text_area(
        "Student IDs B",
        placeholder="Enter Student IDs",
        height=160,
        label_visibility="collapsed"
    )

# Analyze Button
left, center, right = st.columns([1, 1, 1])

with center:

    analyze = st.button(
        "Analyze",
        use_container_width=True
    )

if analyze:

    if not course_a.strip() or not course_b.strip():

        st.warning("Please enter both course names.")

    else:

        # 2. Processing
        A = set(input_a.replace(",", " ").split())
        B = set(input_b.replace(",", " ").split())

        # Set Operations
        intersection = A & B
        union = A | B
        only_a = A - B
        only_b = B - A

        # Inclusion-Exclusion Principle
        total = len(A) + len(B) - len(intersection)

        # 3. Output
        st.divider()

        st.markdown(
            '<div class="results-title">'
            'Analysis Results'
            '</div>',
            unsafe_allow_html=True
        )

        # Results Cards
        results = [
            (f"{course_a} Students", len(A)),
            (f"{course_b} Students", len(B)),
            (f"{course_a} Only", len(only_a)),
            (f"{course_b} Only", len(only_b)),
            ("Common Students", len(intersection))
        ]

        cards = ""

        for index, (label, count) in enumerate(results):

            box_class = "metric-box"

            if index == 4:
                box_class += " common-box"

            cards += (
                f'<div class="{box_class}">'
                f'{escape(label)}'
                f'<div class="number">{count}</div>'
                f'</div>'
            )

        st.markdown(
            f'<div class="results-grid">{cards}</div>',
            unsafe_allow_html=True
        )

        # Total Unique Students
        st.markdown(
            f'<div class="total-box">'
            f'Total Unique Students'
            f'<div class="total-number">{total}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

        # Student Details
        with st.expander("View Details"):

            details = [
                ("Common Student IDs", intersection),
                (f"{course_a} Only", only_a),
                (f"{course_b} Only", only_b),
                ("All Unique Student IDs", union)
            ]

            for label, students in details:

                ids = ", ".join(sorted(students)) or "None"

                st.markdown(
                    f'<div class="detail-title">'
                    f'{escape(label)}</div>'
                    f'<div class="detail-ids">'
                    f'{escape(ids)}</div>',
                    unsafe_allow_html=True
                )



