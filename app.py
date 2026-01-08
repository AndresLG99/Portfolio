import streamlit as st

st.set_page_config(page_title="Andres Lopez - Data Science Portfolio", layout="wide")

# Hero section
st.title("Andres Lopez")
st.markdown("Data Analyst | Data Visualization | Civil Engineer | Construction | Financial Reports | Excel - SQL - Power BI - Python")

col1, col2 = st.columns(2)
with col1:
    st.header("About")
    st.write("""
    Data Analyst and Civil Engineer with experience in structural modeling and applied analytics using datasets to create dashboards. 
    Skilled in Python, Visualization tools, and Excel, combining engineering judgment with data-driven problem solving. 
    Proven ability to manage complex design projects and improve workflows in multi-disciplinary teams.
    
    Skills: Python, SQL, Visualization Tools, Spreadsheets, Version Control Systems, Notebooks, ERP/CRM, Drafting and Modeling Tools, Project Planning Tools
    """)
with col2:
    st.header("Contact")
    st.link_button("💼 LinkedIn","https://www.linkedin.com/in/andres-lopez-456632239")
    st.link_button("📂 GitHub","https://github.com/AndresLG99")
    st.link_button("📧 Email","mailto:ing.andlopgam5@gmail.com")
    st.header("Resume")
    try:
        pdf_bytes = open("resume.pdf", "rb").read()
        st.download_button(
            label="📄 Download Resume",
            data=pdf_bytes,
            file_name="resume.pdf",
            mime="application/pdf"
        )
    except FileNotFoundError:
        st.warning("📄 Place 'resume.pdf' in the same folder as app.py, then refresh.")

# Projects section
st.header("Projects")
col1, col2 = st.columns(2)
with col1:
    st.subheader("Project 1: 2026 FIFA World Cup Prediction")
    st.write("Interactive pandas demo for missing values. (PENDING)")
    # Add st.dataframe(your_df) or st.plotly_chart()
    st.link_button("Project 1", "https://github.com/AndresLG99/2026-FIFA-World-Cup-Prediction.git")
with col2:
    st.subheader("Project 2: Learning Python")
    st.write("KNN/SVM comparison with metrics. (PENDING)")
    # Embed your model demo here
    st.link_button("Project 2", "https://github.com/AndresLG99/learning_python.git")

st.header("Skills")
python = ["Pandas", "Numpy", "Matplotlib", "Seaborn", "Scikit-learn", "Streamlit"]
sql = ["PostgreSQL", "Microsoft SQL"]
vis = ["Microsoft Power BI", "Tableau", "Excel Dashboards", "Microsoft Visio", "Microsoft PowerPoint", "Canva"]
excel = ["Microsoft Excel", "Google Sheets"]
vcs = ["Git", "GitHub"]
nb = ["Jupyter Notebook", "Google Collab"]
erp = ["VS Control"]
draft = ["AutoCAD", "Revit", "Tekla"]
plan = ["Microsoft Project"]

skills = [python, sql, vis, excel, vcs, nb, erp, draft, plan]
skills_headers = ["Python", "SQL", "Visualization Tools", "Spreadsheets", "Version Control Systems", "Notebooks", "ERP/CRM", "Drafting and Modeling Tools", "Project Planning Tools"]

# 3 main columns for entire categories
col1, col2, col3 = st.columns(3)

for i, (header, skill_list) in enumerate(zip(skills_headers, skills)):
    col = [col1, col2, col3][i % 3]  # Assign to col1, col2, col3 cycling

    with col:
        st.subheader(header)
        for skill in skill_list:
            st.badge(skill)

st.markdown("---")
st.markdown("© 2026 Andres Lopez")
