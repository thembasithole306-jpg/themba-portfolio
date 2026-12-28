from pathlib import Path
import streamlit as st

# ---------------------------------------------------------
# THEMBA GIFT SITHOLE - PERSONAL PORTFOLIO
# Replace the clearly marked placeholders before publishing.
# ---------------------------------------------------------

st.set_page_config(
    page_title="Themba Gift Sithole | Portfolio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Theme styling: dark navy with blue accents.
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(145deg, #061426 0%, #0b1f3a 55%, #102b4d 100%);
        color: #edf4ff;
    }
    [data-testid="stSidebar"] {
        background: #07172b;
        border-right: 1px solid #1e3a5f;
    }
    h1, h2, h3 { color: #f4f8ff; }
    p, li, label { color: #d5e3f5; }
    .hero {
        padding: 2.2rem;
        border: 1px solid #24476f;
        border-radius: 22px;
        background: linear-gradient(120deg, #0c2340, #12365d);
        margin-bottom: 1.2rem;
    }
    .eyebrow {
        color: #76b7ff;
        text-transform: uppercase;
        letter-spacing: .14em;
        font-size: .78rem;
        font-weight: 700;
    }
    .hero h1 { font-size: clamp(2.1rem, 5vw, 3.7rem); margin: .35rem 0; }
    .hero h3 { color: #9bcaff; font-weight: 500; margin-top: .2rem; }
    .muted { color: #aec5df; }
    .card {
        padding: 1.15rem;
        border: 1px solid #24476f;
        border-radius: 16px;
        background: rgba(12, 35, 64, .82);
        min-height: 120px;
        margin-bottom: .7rem;
    }
    a { color: #83c0ff !important; }
    div.stButton > button, div.stDownloadButton > button {
        border-radius: 10px;
        border: 1px solid #438bd3;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Public contact details: add only contact channels you are comfortable
# making public. Do not add a home address or referees' private numbers.
PUBLIC_EMAIL = "ADD_YOUR_APPROVED_PROFESSIONAL_EMAIL"
LINKEDIN_URL = "ADD_YOUR_LINKEDIN_URL"
GITHUB_URL = "https://github.com/thembasithole306-jpg"
INK_TO_SOUL_URL = "https://thembasithole306-jpg.github.io/inktosoul/"
CV_PATH = Path("assets/cv.pdf")

PAGES = [
    "Home",
    "About",
    "Education",
    "Skills",
    "Projects",
    "Achievements",
    "Leadership",
    "Contact",
]

with st.sidebar:
    st.markdown("## THEMBA GIFT SITHOLE")
    st.caption("Computer Science Student")
    page = st.radio("Navigation", PAGES, label_visibility="visible")
    st.divider()
    st.caption("University of the Western Cape")
    st.caption("Expected graduation: 2027")

if page == "Home":
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">Computer Science · University of the Western Cape</div>
            <h1>Hello, I'm Themba Gift Sithole.</h1>
            <h3>Computer Science Student | Aspiring Software Developer</h3>
            <p class="muted">
                I am developing my skills in programming, computational thinking
                and problem-solving, and building practical projects as I grow
                towards a career in technology.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    a, b, c = st.columns(3)
    a.metric("Academic average", "86.25%", help="As stated in the CV you shared.")
    b.metric("Expected graduation", "2027")
    c.metric("University", "UWC")
    st.subheader("Explore my portfolio")
    st.write(
        "Learn about my academic journey, technical skills, projects, "
        "achievements and leadership experience."
    )
    x, y = st.columns(2)
    with x:
        st.link_button("View my GitHub", GITHUB_URL, use_container_width=True)
    with y:
        st.link_button("Explore INK TO SOUL", INK_TO_SOUL_URL, use_container_width=True)

elif page == "About":
    st.title("About me")
    st.write(
        "I am a Bachelor of Science in Computer Science student at the "
        "University of the Western Cape. I have a strong academic interest "
        "in mathematics, programming and problem-solving, and I enjoy using "
        "technology to explore ideas and build useful digital experiences."
    )
    st.write(
        "I value continuous learning, collaboration, leadership and applying "
        "what I learn through practical projects."
    )
    st.info(
        "This biography is a first draft based on the CV and details provided. "
        "We can refine it with your own words and career interests."
    )

elif page == "Education":
    st.title("Education")
    st.markdown("### University of the Western Cape")
    st.write("**Bachelor of Science in Computer Science**")
    st.write("March 2024 – Present · Expected completion: 2027")
    st.write("Selected modules:")
    st.write("- MAT211")
    st.write("- MAT212")
    st.write("- STA221")
    st.write("- CSC212")
    st.divider()
    st.markdown("### Steve Bikoville Secondary School")
    st.write("2019 – 2023")

elif page == "Skills":
    st.title("Technical skills")
    st.caption(
        "Skills below are drawn from your CV. Proficiency should be confirmed "
        "for each technology before we publish detailed skill ratings."
    )
    groups = {
        "Programming and web": ["Python", "Java", "HTML", "CSS"],
        "Computer Science foundations": [
            "Data Structures and Algorithms",
            "Object-Oriented Programming",
            "Problem-solving and debugging",
        ],
        "Databases and tools": ["MySQL", "Git", "GitHub", "Microsoft Word", "Excel", "PowerPoint"],
    }
    for heading, items in groups.items():
        st.markdown(f"### {heading}")
        st.write(" · ".join(items))

elif page == "Projects":
    st.title("Projects")
    st.markdown("### INK TO SOUL")
    st.write(
        "A personal poetry website created to provide a digital space for "
        "creative writing and poetic expression."
    )
    st.caption("Technologies: HTML and CSS")
    st.link_button("Visit the live website", INK_TO_SOUL_URL)
    st.link_button("View GitHub profile", GITHUB_URL)
    st.divider()
    st.markdown("### Academic and programming projects")
    st.write(
        "Additional coursework and programming projects will be added here "
        "as their descriptions, technologies and repository links are confirmed."
    )
    st.markdown("### Python Tic-Tac-Toe")
    st.write(
        "A learning project demonstrating Python programming fundamentals "
        "and game logic. Add the repository link when it is published."
    )

elif page == "Achievements":
    st.title("Achievements")
    st.markdown(
        """
        - Dean's List student with an average of **86.25%**.
        - Achieved over **90% in Grade 12 Mathematics**.
        - Consistently ranked in the **Top 5** in high school.
        - Participated in the University of the Western Cape Mathematics
          Olympiad and achieved a **Top 5** position, as stated in the CV.
        """
    )

elif page == "Leadership":
    st.title("Leadership and involvement")
    st.markdown("### Vice Chairperson — Kutlwanong Promaths Alumni Executive")
    st.write("2025 – Present")
    st.write(
        "Contributing to initiatives, event coordination and academic "
        "development within the alumni community."
    )
    st.divider()
    st.markdown("### Church media team")
    st.write(
        "Contributes to creative content and community engagement as an "
        "active member of the media team."
    )
    st.divider()
    st.markdown("### Mentoring")
    st.write(
        "Interested in supporting and mentoring others in mathematics "
        "and programming."
    )

elif page == "Contact":
    st.title("Contact")
    st.write(
        "I welcome professional networking and opportunities related to "
        "internships, graduate programmes and software development."
    )
    st.link_button("GitHub profile", GITHUB_URL, use_container_width=True)

    if PUBLIC_EMAIL != "ADD_YOUR_APPROVED_PROFESSIONAL_EMAIL":
        st.link_button(
            "Send me an email",
            f"mailto:{PUBLIC_EMAIL}",
            use_container_width=True,
        )
    else:
        st.caption("Professional email link will be added after you confirm the address.")
    if LINKEDIN_URL != "ADD_YOUR_LINKEDIN_URL":
        st.link_button("LinkedIn profile", LINKEDIN_URL, use_container_width=True)

    st.caption(
        "For privacy, this public portfolio does not display a home address, "
        "personal referee details or a personal phone number."
    )

st.divider()
st.caption("© Themba Gift Sithole · Personal Portfolio")
