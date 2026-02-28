# 🔒 Smart Contract Vulnerability Scanner (SCVS)

[![Solidity](https://img.shields.io/badge/Solidity-%23363636?style=for-the-badge&logo=solidity&logoColor=white)](https://soliditylang.org/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

A professional-grade cybersecurity tool designed to identify common security vulnerabilities in Solidity smart contracts before deployment. SCVS combines pattern-based detection with a clean, intuitive web interface to help developers secure their blockchain applications.

---

## 🚀 Key Features

-   **Reentrancy Attack Detection**: Identifies external calls that could be exploited by malicious contracts.
-   **Arithmetic Vulnerabilities**: Flags potential integer overflows and underflows.
-   **Access Control Analysis**: Detects functions lacking proper modifiers (e.g., `onlyOwner`).
-   **Security Best Practices**: Finds unchecked external calls and hardcoded addresses.
-   **Interactive Dashboard**: Real-time analysis with detailed security reports and remediation advice.
-   **Dual Input Methods**: Paste Solidity code directly or upload `.sol` files.

---

## 🛠️ Architecture

SCVS is built with a modular design, ensuring ease of extension and maintenance:

-   **`scanner/analyzer.py`**: The core analysis engine that parses Solidity code.
-   **`scanner/patterns.py`**: Reusable security patterns for vulnerability detection.
-   **`scanner/reporter.py`**: Logic for generating structured security findings.
-   **`app.py`**: A stunning Streamlit web interface for a premium user experience.

---

## 📥 Installation

Ensure you have Python 3.8+ installed.

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/SmrtVulScanner.git
    cd SmrtVulScanner
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

---

## 🖥️ Usage

1.  **Launch the Web Interface**:
    ```bash
    streamlit run app.py
    ```

2.  **Run the CLI Test Suite**:
    ```bash
    python test_scanner.py
    ```

---

## 🛡️ Vulnerabilities Detected

| Vulnerability | Description | Severity |
| :--- | :--- | :--- |
| **Reentrancy** | Hijacking external calls to re-enter a function. | 🔴 High |
| **Integer Overflow** | Arithmetic results exceeding storage limits. | 🟠 Medium |
| **Unchecked Calls** | External calls without return value validation. | 🟡 Low |
| **Access Control** | Missing restrictions on sensitive functions. | 🔴 High |
| **Hardcoded Address** | Use of static Ethereum addresses. | 🟡 Low |

---

## 🔮 Future Roadmap

-   [ ] **AI-Powered Analysis**: Integration of LLMs for deeper semantic understanding.
-   [ ] **Static Analysis (AST)**: Move beyond regex to Abstract Syntax Tree analysis.
-   [ ] **Export Reports**: Generate PDF, JSON, and Markdown security audits.
-   [ ] **CI/CD Integration**: Automatic scanning on GitHub Pull Requests.

---

## ⚖️ Disclaimer

*SCVS is an automated tool designed to assist in security audits. It does not replace a manual code review by professional security researchers. Always ensure your contracts are thoroughly audited before deploying to any mainnet.*

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
