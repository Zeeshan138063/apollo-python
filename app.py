import streamlit as st
import requests
import pandas as pd
import json
from datetime import datetime

# --- CONFIGURATION ---
st.set_page_config(
    page_title="Apollo Insight | Premium Search",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,700;1,700&display=swap');

    /* Light luxury Variables */
    :root {
        --primary-blue: #0070f3;
        --secondary-blue: #00dfd8;
        --bg-main: #fcfcfc;
        --card-surface: #ffffff;
        --border-color: #e1e4e8;
        --input-bg: #f6f8fa;
        --text-deep: #1a1a1a;
        --text-medium: #444444;
        --text-subtle: #6a737d;
        --shimmer-color: rgba(0, 112, 243, 0.05);
    }

    .stApp {
        background: radial-gradient(circle at 50% 0%, #ffffff 0%, #f6f8fa 100%);
        color: var(--text-deep);
        font-family: 'Outfit', sans-serif;
    }

    /* Professional Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #f6f8fa !important;
        border-right: 1px solid var(--border-color) !important;
    }

    section[data-testid="stSidebar"] hr {
        border-color: var(--border-color);
    }

    /* High-Contrast Visibility Fix */
    .stApp, .stApp p, .stApp span, .stApp label, .stApp li {
        color: var(--text-deep) !important;
    }

    .stApp small, .stApp .stCaption, .stApp [data-testid="stWidgetLabel"] p {
        color: var(--text-subtle) !important;
        font-weight: 400 !important;
    }

    /* Premium Input Boxes */
    .stTextInput input, .stTextArea textarea, .stSelectbox [data-baseweb="select"], .stMultiSelect {
        background-color: var(--card-surface) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        color: var(--text-deep) !important;
        font-size: 0.9rem !important;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
    }

    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: var(--primary-blue) !important;
        box-shadow: 0 0 0 3px rgba(0, 112, 243, 0.1) !important;
    }

    /* Alert Boxes Overlay */
    [data-testid="stNotification"] {
        background-color: #ffffff !important;
        border: 1px solid var(--border-color) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05) !important;
    }
    
    [data-testid="stNotification"] p {
        color: var(--text-deep) !important;
    }

    /* Toggle Contrast Fix */
    .stCheckbox label div[data-testid="stMarkdownContainer"] p {
        color: var(--text-deep) !important;
    }

    /* Elegant Headers */
    .header-container {
        padding: 5rem 0 3rem 0;
        text-align: center;
        background: radial-gradient(circle at 50% 100%, rgba(0, 112, 243, 0.05) 0%, transparent 70%);
    }

    .header-text {
        font-family: 'Playfair Display', serif;
        font-size: 5.5rem;
        font-weight: 700;
        letter-spacing: -3px;
        background: linear-gradient(135deg, #1a1a1a 30%, #666666 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px !important;
    }

    .sub-text {
        color: var(--text-subtle);
        font-size: 0.9rem;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-top: 0px !important;
        font-weight: 600;
    }

    /* Shimmer Animation */
    @keyframes shimmer {
        0% { background-position: -1000px 0; }
        100% { background-position: 1000px 0; }
    }

    .shimmer-effect {
        background: linear-gradient(90deg, #f6f8fa 25%, #e1e4e8 50%, #f6f8fa 75%);
        background-size: 1000px 100%;
        animation: shimmer 2.5s infinite linear;
    }

    /* Premium Cards & Containers */
    .metric-card {
        background-color: var(--card-surface);
        border: 1px solid var(--border-color);
        padding: 2.5rem 1.5rem;
        border-radius: 12px;
        text-align: center;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }

    .metric-card:hover {
        border-color: var(--primary-blue);
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
    }

    /* Professional Banner */
    .banner-premium {
        background-color: #f6f8fa;
        border: 1px solid var(--border-color);
        border-left: 3px solid var(--primary-blue);
        padding: 2rem;
        border-radius: 8px;
        margin: 2rem 0;
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
    }

    /* Action Buttons */
    div.stButton > button {
        background-color: var(--primary-blue) !important;
        color: white !important;
        border: none !important;
        padding: 0.8rem 2rem !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
    }

    div.stButton > button:hover {
        filter: brightness(1.1) !important;
        box-shadow: 0 4px 12px rgba(0, 112, 243, 0.3);
    }

    /* Data Table Sophistication */
    .main table {
        width: 100%;
        border-collapse: collapse;
        border: 1px solid var(--border-color);
        border-radius: 8px;
        overflow: hidden;
        margin-top: 2rem;
        background-color: white;
    }

    th {
        background-color: #f6f8fa !important;
        border-bottom: 2px solid var(--border-color) !important;
        color: var(--text-subtle) !important;
        text-transform: uppercase !important;
        font-size: 0.75rem !important;
        letter-spacing: 1px;
        padding: 1rem !important;
        text-align: left !important;
    }

    td {
        padding: 1rem !important;
        border-bottom: 1px solid var(--border-color) !important;
        color: var(--text-medium) !important;
        font-size: 0.9rem;
    }

    tr:hover {
        background-color: #f9fafb !important;
    }

    /* Status Badges */
    .badge-verified {
        background-color: rgba(0, 112, 243, 0.1);
        color: var(--primary-blue);
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.5px;
    }

</style>
""", unsafe_allow_html=True)
# --- UTILITIES ---
@st.cache_data
def load_technologies():
    try:
        df = pd.read_csv("supported_technologies.csv")
        techs = df["Technology"].unique().tolist()
        # Create mapping of Name -> UID (lowercase, spaces/periods to underscores)
        mapping = {t: t.lower().replace(" ", "_").replace(".", "_") for t in techs}
        return mapping
    except Exception as e:
        st.error(f"Error loading technologies: {e}")
        return {}

def search_apollo(api_key, filters):
    url = "https://api.apollo.io/api/v1/mixed_people/api_search"
    headers = {
        "Cache-Control": "no-cache",
        "Content-Type": "application/json",
        "accept": "application/json",
        "X-Api-Key": api_key
    }
    payload = {k: v for k, v in filters.items() if v is not None and v != [] and v != ""}
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"❌ API Error: {str(e)}")
        return None

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("<h2 style='font-family: Playfair Display, serif; color: white; margin-bottom: 0;'>Access</h2>", unsafe_allow_html=True)
    api_key = st.text_input("Master API Key", type="password", placeholder="Paste key here")
    
    st.markdown("<br><h2 style='font-family: Playfair Display, serif; color: white; margin-bottom: 0;'>Refine</h2>", unsafe_allow_html=True)
    
    q_keywords = st.text_input("Global Keywords", placeholder="SaaS lead, AI dev...")
    
    person_titles = st.text_area("Job Titles (comma separated)", placeholder="CEO, Founder, Marketing Manager...")
    
    include_similar_titles = st.toggle("Include Similar Titles", value=True)
    
    person_seniorities = st.multiselect(
        "Seniority",
        ["owner", "founder", "c_suite", "partner", "vp", "head", "director", "manager", "senior", "entry", "intern"],
        default=["owner", "founder", "c_suite"]
    )
    
    person_locations = st.text_area("Personal Locations", placeholder="San Francisco, London...")
    
    organization_locations = st.text_area("HQ Locations", placeholder="California, Ireland...")

    q_organization_domains_list = st.text_area("Org Domains", placeholder="apollo.io, microsoft.com...")

    contact_email_status = st.multiselect(
        "Email Status",
        ["verified", "unverified", "likely to engage", "unavailable"],
        default=["verified"]
    )

    organization_num_employees_ranges = st.multiselect(
        "Employee Count",
        ["1,10", "11,20", "21,50", "51,100", "101,200", "201,500", "501,1000", "1001,2000", "2001,5000", "5001,10000", "10001,100000"]
    )

    revenue_range = st.slider(
        "Revenue Range ($M)",
        0, 1000, (0, 1000),
        help="Filter by company revenue in millions"
    )

    # Load Tech Stack
    tech_mapping = load_technologies()
    tech_options = list(tech_mapping.keys())
    
    selected_techs_all = st.multiselect(
        "Powered By (ALL of these)",
        options=tech_options,
        help="Find people whose employers use ALL selected technologies"
    )

    selected_techs_any = st.multiselect(
        "Powered By (ANY of these)",
        options=tech_options,
        help="Find people whose employers use ANY of the selected technologies"
    )

    selected_techs_exclude = st.multiselect(
        "Exclude Tech Stack",
        options=tech_options,
        help="EXCLUDE people whose employers use any of these technologies"
    )

    hiring_for = st.text_area("Hiring For (Job Titles)", placeholder="sales manager, research analyst...")

    per_page = st.select_slider("Batch Size", options=[10, 25, 50, 100], value=25)
    
    st.markdown("<div style='margin-top: 10px'></div>", unsafe_allow_html=True)
    search_button = st.button("🚀 Execute Prospecting")

# --- MAIN PAGE ---
st.markdown("""
<div class="header-container">
    <h1 class="header-text">Apollo Insight</h1>
    <p class="sub-text">Precision engineering for the modern network.</p>
</div>
""", unsafe_allow_html=True)

if not api_key:
    st.markdown("""
    <div class="banner-premium">
        <span style="color: var(--primary-blue); font-weight: 700; letter-spacing: 1.5px;">AUTHENTICATION REQUIRED</span>
        <span style="color: var(--text-subtle); font-size: 0.9rem;">Please provide your master API key in the sidebar to initialize the real-time processing engine.</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("The system is standing by. All filters and results will be reflected live once authenticated.")

elif search_button:
    # Map selected techs to UIDs
    tech_uids_all = [tech_mapping[t] for t in selected_techs_all]
    tech_uids_any = [tech_mapping[t] for t in selected_techs_any]
    tech_uids_exclude = [tech_mapping[t] for t in selected_techs_exclude]

    filters = {
        "q_keywords": q_keywords,
        "person_titles": [t.strip() for t in person_titles.split(",")] if person_titles else None,
        "include_similar_titles": include_similar_titles,
        "person_seniorities": person_seniorities,
        "person_locations": [l.strip() for l in person_locations.split(",")] if person_locations else None,
        "organization_locations": [l.strip() for l in organization_locations.split(",")] if organization_locations else None,
        "q_organization_domains_list": [d.strip() for d in q_organization_domains_list.split(",")] if q_organization_domains_list else None,
        "contact_email_status": contact_email_status,
        "organization_num_employees_ranges": organization_num_employees_ranges,
        "revenue_range[min]": revenue_range[0] * 1000000 if revenue_range[0] > 0 else None,
        "revenue_range[max]": revenue_range[1] * 1000000 if revenue_range[1] < 1000 else None,
        "currently_using_all_of_technology_uids": tech_uids_all if tech_uids_all else None,
        "currently_using_any_of_technology_uids": tech_uids_any if tech_uids_any else None,
        "currently_not_using_any_of_technology_uids": tech_uids_exclude if tech_uids_exclude else None,
        "q_organization_job_titles": [t.strip() for t in hiring_for.split(",")] if hiring_for else None,
        "per_page": per_page
    }
    
    # Placeholder for shimmer effect during request
    request_container = st.empty()
    request_container.markdown('<div class="metric-card shimmer-effect" style="padding: 1rem;">⚡ INITIALIZING HIGH-PRIORITY PROSPECTING...</div>', unsafe_allow_html=True)

    data = search_apollo(api_key, filters)
    request_container.empty()
        
    if data:
        total = data.get("total_entries", 0)
        people = data.get("people", [])
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f'<div class="metric-card"><small style="color: var(--text-subtle); letter-spacing: 2px;">TOTAL VOLUME</small><h2 style="font-family: Playfair Display; margin: 10px 0; font-size: 3rem;">{total:,}</h2></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="metric-card"><small style="color: var(--text-subtle); letter-spacing: 2px;">RECORDS RETRIEVED</small><h2 style="font-family: Playfair Display; margin: 10px 0; font-size: 3rem;">{len(people)}</h2></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="metric-card"><small style="color: var(--primary-blue); letter-spacing: 2px;">SYSTEM STATUS</small><h2 style="font-family: Playfair Display; margin: 10px 0; font-size: 3rem;">OPTIMAL</h2></div>', unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if people:
            # Prepare data for table
            formatted_people = []
            for p in people:
                org = p.get("organization", {})
                is_verified = p.get("has_email")
                status_html = f'<span class="badge-verified">{"VERIFIED" if is_verified else "PENDING"}</span>'
                
                formatted_people.append({
                    "NAME": f"{p.get('first_name', '')} {p.get('last_name_obfuscated', '')}",
                    "POSITION": p.get("title", "N/A"),
                    "COMPANY": org.get("name", "N/A"),
                    "REACH": status_html,
                    "LAST SEEN": p.get("last_refreshed_at", "")[:10]
                })
            
            # Using HTML for the table to allow the badge styling
            df = pd.DataFrame(formatted_people)
            st.write(df.to_html(escape=False, index=False, border=0), unsafe_allow_html=True)
        else:
            st.warning("No high-fidelity records found for the specified parameters.")

# --- FOOTER ---
st.markdown("<br><br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: #6a737d; font-size: 0.7rem; letter-spacing: 3px; font-weight: 600;">
    VERSION 4.0 • LIGHT LUXURY EDITION • POWERED BY ANTIGRAWITY
</div>
""", unsafe_allow_html=True)
