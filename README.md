<div align="center">

# 🔒 CodeAlpha Task 3: Secure Code Review

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Security Review](https://img.shields.io/badge/Security-Review-red)](https://github.com)
[![Vulnerabilities](https://img.shields.io/badge/Vulnerabilities-8-orange)](https://github.com)
[![CodeAlpha](https://img.shields.io/badge/CodeAlpha-Internship-green)](https://codealpha.com)

</div>
\# 🔒 CodeAlpha Task 3: Secure Code Review



\## Project Overview

A comprehensive security code review of a vulnerable Python Flask application, conducted as part of the \*\*CodeAlpha Cyber Security Internship\*\*.



This project demonstrates:

\- Manual code review techniques

\- Identification of OWASP Top 10 vulnerabilities

\- Static analysis using Bandit

\- Secure coding remediation



\---



\## 🚨 Vulnerabilities Found (8 Total)



| Severity | Vulnerability | Location |

|----------|--------------|----------|

| \*\*CRITICAL\*\* | Command Injection (eval) | `/debug/eval` endpoint |

| \*\*CRITICAL\*\* | Plaintext Password Storage | `users.json` + register function |

| \*\*HIGH\*\* | Path Traversal | `/profile/image` endpoint |

| \*\*HIGH\*\* | Hardcoded Secret Key | `app.secret\_key = "supersecretkey123"` |

| \*\*MEDIUM\*\* | Missing Input Validation | Register function |

| \*\*MEDIUM\*\* | Insecure Direct Object Reference (IDOR) | `/user/<username>` endpoint |

| \*\*MEDIUM\*\* | Weak Authentication Logic | Login function |

| \*\*LOW\*\* | Debug Mode Enabled | `app.run(debug=True)` |



\---



\## 📁 Repository Structure



```

CodeAlpha\_SecureCodeReview\_Python/

│

├── vulnerable\_app.py          # Intentionally insecure version

├── secure\_app.py              # Patched, secure version

├── requirements.txt           # Python dependencies

├── README.md                  # This file

├── SECURITY\_FINDINGS.txt      # Detailed findings log

├── bandit\_report.html         # Static analysis results

│

└── screenshots/               # Evidence of vulnerabilities

&#x20;   ├── 01\_plaintext\_passwords.png

&#x20;   ├── 02\_command\_injection.png

&#x20;   ├── 03\_path\_traversal.png

&#x20;   ├── 04\_xss\_registration.png

&#x20;   ├── 05\_idor.png

&#x20;   ├── 06\_hardcoded\_secret.png

&#x20;   └── 07\_debug\_error.png

```



\---



\## 🛠️ How to Run the Vulnerable Application



\### Prerequisites

\- Python 3.8 or higher

\- pip package manager



\### Installation Steps



1\. \*\*Clone the repository\*\*

```bash

git clone https://github.com/YOUR\_USERNAME/CodeAlpha\_SecureCodeReview\_Python.git

cd CodeAlpha\_SecureCodeReview\_Python

```



2\. \*\*Create virtual environment\*\*

```bash

python -m venv venv

source venv/bin/activate  # On Windows: venv\\Scripts\\activate

```



3\. \*\*Install dependencies\*\*

```bash

pip install -r requirements.txt

```



4\. \*\*Run the vulnerable app\*\*

```bash

python vulnerable\_app.py

```



5\. \*\*Open browser and navigate to\*\*

```

http://localhost:5000

```



\---



\## 🧪 Testing the Vulnerabilities



\### Test 1: Command Injection (CRITICAL)

```

http://localhost:5000/debug/eval?expr=\_\_import\_\_('os').getcwd()

```

\*\*Result:\*\* Shows current directory path



\### Test 2: Path Traversal (HIGH)

```

http://localhost:5000/profile/image?file=../../secret.txt

```

\*\*Result:\*\* Reads arbitrary files from system



\### Test 3: Plaintext Passwords (CRITICAL)

```bash

type users.json

```

\*\*Result:\*\* Shows passwords in plain text



\### Test 4: XSS via Missing Validation (MEDIUM)

Register with username: `<script>alert('XSS')</script>`



\### Test 5: IDOR (MEDIUM)

```

http://localhost:5000/user/admin

```

\*\*Result:\*\* Reveals if any username exists



\---



\## ✅ Secure Version Fixes



The `secure\_app.py` file implements these fixes:



| Vulnerability | Fix Applied |

|---------------|-------------|

| Command Injection | Removed `/debug/eval` endpoint entirely |

| Plaintext Passwords | `werkzeug.security.generate\_password\_hash()` |

| Path Traversal | Path sanitization + whitelist check |

| Hardcoded Secret | `os.environ.get()` + `secrets.token\_hex()` |

| Missing Validation | Regex pattern `^\[a-zA-Z0-9\_]{3,20}$` |

| IDOR | Added `@login\_required` decorator |

| Debug Mode | `debug = os.environ.get("FLASK\_DEBUG", "False")` |



\---



\## 🛡️ Secure Coding Best Practices Demonstrated



1\. \*\*Never use eval() or exec() on user input\*\*

2\. \*\*Always hash passwords\*\* (bcrypt/argon2/werkzeug)

3\. \*\*Validate all input\*\* with whitelists/regex

4\. \*\*Use environment variables\*\* for secrets

5\. \*\*Sanitize file paths\*\* to prevent traversal

6\. \*\*Implement proper access controls\*\*

7\. \*\*Disable debug mode in production\*\*

8\. \*\*Keep dependencies updated\*\*



\---



\## 🔧 Tools Used



| Tool | Purpose |

|------|---------|

| \*\*Bandit\*\* | Static security analysis for Python |

| \*\*Manual Review\*\* | OWASP Top 10 mapping |

| \*\*Flask\*\* | Web framework (vulnerable version) |



\### Run Bandit Scan

```bash

pip install bandit

bandit vulnerable\_app.py -r -f html -o bandit\_report.html

```



\---



\## 📊 Sample Findings Summary



```

F-02: COMMAND INJECTION (CRITICAL)

Location: /debug/eval endpoint

Impact: Remote Code Execution

Fix: Remove eval() endpoint



F-04: PLAINTEXT PASSWORDS (CRITICAL)

Location: users.json

Impact: Complete data breach

Fix: Use password hashing

```



\---



\## ⚠️ Important Notice



> \*\*This repository contains intentionally vulnerable code for educational purposes only.\*\*

> 

> - ❌ DO NOT deploy `vulnerable\_app.py` to production

> - ❌ DO NOT expose it to the internet

> - ❌ DO NOT use real passwords or sensitive data

> - ✅ ONLY run on localhost for learning

> - ✅ Delete after completing the exercise



\---



\## 👤 Author



\*\*Mahendra Babu\*\*  

Cyber Security Intern at CodeAlpha  

\[GitHub Profile](https://github.com/meesalamahendra133)

\[Linkdin profile](www.linkedin.com/in/mahendra-babu-meesala-0714l3)



\*\*Project Date:\*\* June 2026



\---



\## 📝 License



This project is for \*\*educational purposes only\*\*. No license for production use.



\---



\## 🏷️ Tags



`cybersecurity` `secure-coding` `python` `flask` `vulnerability-assessment` `code-review` `owasp-top-10` `internship`



\---



\## 📧 Contact



For questions or feedback, please open an issue on this repository.



\---



\## ⭐ Show Your Support



If this project helped you learn about secure coding, please give it a star!

