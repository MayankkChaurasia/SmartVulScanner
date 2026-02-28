"""
Streamlit web interface for the Smart Contract Vulnerability Scanner.

This module provides a web interface where users can paste Solidity code or upload .sol files
to scan for vulnerabilities.
"""

import streamlit as st
from scanner.analyzer import SmartContractAnalyzer
from scanner.reporter import SecurityReport

# Set page configuration
st.set_page_config(
    page_title="Smart Contract Vulnerability Scanner",
    page_icon="🔒",
    layout="wide"
)

# Custom CSS for dark theme with macOS SF font
st.markdown("""
<style>
/* Import San Francisco font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* Dark theme styles with SF font */
body {
    background-color: #000000;
    color: #ffffff;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
}

/* Header styling */
h1, h2, h3, h4, h5, h6 {
    color: #ffffff;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
    font-weight: 600;
}

/* Button styling */
.stButton > button {
    background-color: #333333;
    color: white;
    border: 1px solid #555555;
    border-radius: 6px;
    padding: 8px 16px;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
}

.stButton > button:hover {
    background-color: #444444;
    border-color: #777777;
}

/* Text area styling */
textarea {
    background-color: #1e1e1e;
    color: #ffffff;
    border: 1px solid #333333;
    font-family: monospace;
}

/* Info boxes styling */
.stAlert {
    background-color: #2d2d2d;
    border: 1px solid #444444;
    border-radius: 6px;
}

/* Sidebar styling */
.css-1d391kg {
    background-color: #1a1a1a;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    background-color: #1e1e1e;
}

.stTabs [data-baseweb="tab"] {
    color: #cccccc;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
}

.stTabs [aria-selected="true"] {
    color: #ffffff;
    background-color: #333333;
}

/* Code block styling */
.stCodeBlock {
    background-color: #1e1e1e;
    border: 1px solid #333333;
}

/* Custom text styling */
p, div, span {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
}
</style>
""", unsafe_allow_html=True)

# Title and description
st.title("🔒 Smart Contract Vulnerability Scanner")

# Add a subtitle with professional styling
st.markdown("""
<p style='font-size: 18px; color: #cccccc; margin-top: -20px;'>Professional Smart Contract Security Analysis Tool</p>
""", unsafe_allow_html=True)

st.markdown("""
<hr style='border: 1px solid #333333; margin-bottom: 20px;'>

This tool analyzes Solidity smart contracts for common security vulnerabilities.
Upload your contract or paste the code below to get started!

*Check the sidebar for help and to load a sample contract.*
""", unsafe_allow_html=True)

# Initialize session state
if 'scan_results' not in st.session_state:
    st.session_state.scan_results = None

# Create tabs for different input methods
tab1, tab2 = st.tabs(["Paste Code", "Upload File"])

# Tab 1: Paste Code
with tab1:
    # Check if sample contract should be loaded
    if 'sample_contract' in st.session_state:
        default_code = st.session_state.sample_contract
        del st.session_state.sample_contract  # Clear it after loading
    else:
        default_code = ""
    
    solidity_code = st.text_area(
        "Paste your Solidity code here:",
        value=default_code,
        height=300,
        placeholder="// Paste your Solidity smart contract code here..."
    )
    
    if st.button("Scan for Vulnerabilities", key="paste_scan"):
        if solidity_code.strip():
            with st.spinner("Scanning contract for vulnerabilities..."):
                # Initialize analyzer
                analyzer = SmartContractAnalyzer()
                
                # Scan the contract
                findings = analyzer.scan_contract(solidity_code)
                
                # Generate report
                report = SecurityReport(findings)
                st.session_state.scan_results = report.generate_report()
                
                # Display summary
                st.subheader("Scan Summary")
                st.code(report.get_summary())
        else:
            st.warning("Please paste some Solidity code to scan.")

# Tab 2: Upload File
with tab2:
    uploaded_file = st.file_uploader(
        "Upload a .sol file:",
        type=["sol"],
        key="file_uploader"
    )
    
    if uploaded_file is not None:
        # Read the file content
        solidity_code = uploaded_file.read().decode("utf-8")
        
        # Display the code
        st.subheader("Uploaded Contract")
        st.code(solidity_code, language="solidity")
        
        if st.button("Scan Uploaded Contract", key="file_scan"):
            with st.spinner("Scanning contract for vulnerabilities..."):
                # Initialize analyzer
                analyzer = SmartContractAnalyzer()
                
                # Scan the contract
                findings = analyzer.scan_contract(solidity_code)
                
                # Generate report
                report = SecurityReport(findings)
                st.session_state.scan_results = report.generate_report()
                
                # Display summary
                st.subheader("Scan Summary")
                st.code(report.get_summary())

# Display scan results
if st.session_state.scan_results:
    st.markdown("""
    <div style='background-color: #2d2d2d; padding: 15px; border-radius: 10px; margin: 20px 0;'>
        <h2 style='color: #ffffff; margin-top: 0px;'>🛡️ Security Report</h2>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(st.session_state.scan_results)
    
# Sidebar with information
with st.sidebar:
    st.markdown("""
    <div style='background-color: #2d2d2d; padding: 15px; border-radius: 10px; margin-bottom: 20px;'>
        <h2 style='color: #ffffff; margin-top: 0px;'>🔒 SCVS</h2>
        <p style='color: #cccccc; font-size: 14px;'>Smart Contract Vulnerability Scanner</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Add buttons for information in popups
    if st.button("ℹ️ About this Tool", key="about_btn"):
        st.session_state.show_about = not st.session_state.get('show_about', False)
    
    if st.session_state.get('show_about', False):
        st.info("""
        This scanner detects common vulnerabilities in Solidity smart contracts:
        
        - Reentrancy attacks
        - Integer overflow/underflow
        - Unchecked external calls
        - Improper access control
        - Hardcoded addresses
        """)
    
    if st.button("❓ How to Use", key="help_btn"):
        st.session_state.show_help = not st.session_state.get('show_help', False)
        
    if st.session_state.get('show_help', False):
        st.info("""
        1. Paste your Solidity code in the text area OR
        2. Upload a .sol file
        3. Click "Scan for Vulnerabilities"
        4. Review the security report
        """)
    
    if st.button("💡 Tips", key="tips_btn"):
        st.session_state.show_tips = not st.session_state.get('show_tips', False)
        
    if st.session_state.get('show_tips', False):
        st.info("""
        - Always review and test your contracts thoroughly
        - This tool detects common patterns but may have false positives
        - Combine automated scanning with manual code review
        """)
    
    st.markdown("""
    <hr style='border: 1px solid #333333; margin: 20px 0;'>
    """, unsafe_allow_html=True)
    
    # Add a button to load sample contract
    if st.button("📂 Load Sample Contract", key="sample_btn"):
        try:
            with open("sample_vulnerable_contract.sol", "r") as file:
                sample_code = file.read()
            st.session_state.sample_contract = sample_code
            st.success("Sample contract loaded! Switch to the 'Paste Code' tab to view it.")
        except FileNotFoundError:
            st.error("Sample contract file not found.")