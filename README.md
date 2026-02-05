# Web Vulnerability Scanner v1.0

A Python-based security tool that analyzes websites for missing HTTP security headers. Built as part of a learning journey into ethical hacking and penetration testing.

## 🎯 Features

- **Security Header Detection**: Scans target URLs for the presence of critical security headers
- **Colorized Output**: Visual feedback with green (present) and red (missing) indicators
- **Multiple Export Formats**: Save scan results as JSON files
- **Error Handling**: Robust error handling for network issues and invalid URLs
- **User-Friendly Interface**: Clear, formatted output with header descriptions

## 🔍 Security Headers Checked

The scanner currently checks for the following security headers:

| Header | Purpose |
|--------|---------|
| `Strict-Transport-Security` | Enforces HTTPS connections |
| `X-Content-Type-Options` | Prevents MIME sniffing attacks |
| `X-Frame-Options` | Prevents clickjacking attacks |
| `Content-Security-Policy` | Prevents XSS and injection attacks |
| `X-XSS-Protection` | Legacy XSS protection (deprecated but still checked) |
| `Referrer-Policy` | Controls referrer information |
| `Permissions-Policy` | Controls browser features and APIs |
| `X-Permitted-Cross-Domain-Policies` | Restricts cross-domain policy files |

## 📋 Prerequisites

- Python 3.6 or higher
- `requests` library

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/boatengenoch566-hacker/web-vuln-scanner.git
cd web_vuln_scanner
```

2. Install required dependencies:
```bash
pip install requests
```

## 💻 Usage

Run the scanner:
```bash
python scanner.py
```

When prompted, enter a target URL:
```
Enter target URL: example.com
```

The scanner will:
1. Automatically add `https://` if no protocol is specified
2. Fetch the HTTP response headers
3. Analyze security headers
4. Display results with color-coded indicators
5. Optionally save results to a JSON file

### Example Output

```
==================================================
Security Header Scan Results for: https://example.com
==================================================

[+] Security headers found:
  ✓ X-Content-Type-Options - Prevents MIME sniffing
  ✓ Content-Security-Policy - Prevents XSS and other injection attacks

[-] Security headers missing:
  ✗ Strict-Transport-Security - Enforces HTTPS
  ✗ X-Frame-Options - Prevents clickjacking
  ✗ X-XSS-Protection - Legacy XSS protection(deprecated but still checked)
  ✗ Referrer-Policy - Controls referrer information
  ✗ Permissions-Policy - Controls browser features and APIs
  ✗ X-Permitted-Cross-Domain-Policies - Restricts cross-domain policy files

[+] Scan completed!
```

## 📁 Export Options

Results can be saved in **JSON**: Machine-readable format for further processing

## 🛠️ Technical Details

### Project Structure
```
web-vuln-scanner/
├── scanner.py          # Main scanner script
└── README.md          # Project documentation
```

### Key Functions
- `get_target_url()`: Handles user input and URL validation
- `fetch_headers(url)`: Makes HTTP requests with error handling
- `check_security_headers(headers)`: Analyzes headers against security checklist
- `display_results()`: Formats and displays scan results
- `main()`: Orchestrates the scanning workflow

## 🎓 Learning Objectives

This project was built to understand:
- HTTP protocol and security headers
- Python requests library
- Error handling and input validation
- Security best practices for web applications
- OWASP security recommendations

## ⚠️ Disclaimer

This tool is intended for **educational purposes and authorized security testing only**. Always obtain proper authorization before scanning any website you do not own. Unauthorized scanning may be illegal in your jurisdiction.

## 🔮 Roadmap (v1.1 - Coming Soon)

Planned advanced features:
- [ ] Header value validation (checking for weak configurations)
- [ ] Severity ratings for missing headers
- [ ] Detection of insecure headers (Server, X-Powered-By)
- [ ] HTTP method testing (PUT, DELETE, TRACE)
- [ ] SSL/TLS security checks
- [ ] Multiple URL scanning from file input

## 🤝 Contributing

This is a personal learning project, but feedback and suggestions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Share improvement ideas

## 📚 Resources

- [OWASP Secure Headers Project](https://owasp.org/www-project-secure-headers/)
- [MDN Web Docs - HTTP Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)

## 👨‍💻 Author

Built by a self-taught Python learner on a journey to become an ethical hacker.

**Other Projects:**
- DNS Enumeration Tool
- Port Scanner

Check out my [GitHub profile](https://github.com/boatengenoch566-hacker) for more security tools!

## 📄 License

This project is open source and available for educational purposes.

---

**Version:** 1.0  
**Last Updated:** February 2026  
**Status:** Active Development