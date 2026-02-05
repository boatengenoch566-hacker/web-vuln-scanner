import requests
import json
import colorama


class Theme:
    """A simple class to manage terminal colors."""
    HEADER = colorama.Fore.CYAN + colorama.Style.BRIGHT
    SUCCESS = colorama.Fore.GREEN
    WARNING = colorama.Fore.YELLOW + colorama.Style.BRIGHT
    INFO = colorama.Fore.WHITE
    RESET = colorama.Style.RESET_ALL


SECURITY_HEADERS = {
    "Strict-Transport-Security": "Enforces HTTPS",
    "X-Content-Type-Options": "Prevents MIME sniffing",
    "X-Frame-Options": "Prevents clickjacking",
    "Content-Security-Policy": "Prevents XSS and other injection attacks",
    "X-XSS-Protection": "Legacy XSS protection(deprecated but still checked)",
    "Referrer-Policy": "Controls how much information your browser shares about where you came from when you click a link.",
    "Permission-Policy": "Acts as a master switch for browser features like the camera, microphone, or GPS.",
    "X-Permitted-Cross-Domain-Policies": "Handles how Adobe Flash and PDF documents interact with your site."
}


def get_target_url():
    target_url = input(f"{Theme.HEADER}Enter target URL: ")
    if "http://" not in target_url and "https://" not in target_url:
        final_url = f"https://{target_url}"
        return final_url
    else:
        return target_url


def fetch_headers(url):
    try:
        response = requests.get(url, timeout=5)
        target_headers = response.headers
        return target_headers
    except requests.exceptions.Timeout:
        print(f"[-] {Theme.WARNING} Request timed out")
        return None
    except requests.exceptions.ConnectionError:
        print(f"[-] {Theme.WARNING} Could not connect to the target")
        return None
    except Exception as e:
        print(f"[-] {Theme.WARNING} An unexpected error occurred: {e}")
        return None


def check_security_headers(headers):
    present = []
    missing = []
    for header in SECURITY_HEADERS:
        if header in headers:
            present.append(header)
        else:
            missing.append(header)
    return present, missing


def display_results(url, present, missing):
    scan_results = {
        "Present-headers": [],
        "Missing-headers": []
    }
    print("\n" + "="*50)
    print(f"{Theme.HEADER}Security Header Scan Results for: {url}")
    print("="*50)

    if present:
        print(f"\n{Theme.SUCCESS}[+] Security headers found:")
        for header in present:
            description = SECURITY_HEADERS[header]
            scan_results["Present-headers"].append({
                "header": header,
                "description": description
            })
            print(f" ✓ {header} - {description}")
    else:
        print(f"{Theme.WARNING}[-]  No security header present")

    if missing:
        print(f"\n{Theme.WARNING}[-] Security headers missing:")
        for header in missing:
            description = SECURITY_HEADERS[header]
            scan_results["Missing-headers"].append({
                "header": header,
                "description": description
            })
            print(f" ✗ {header} - {description}")
    else:
        print(f"\n{Theme.INFO}[+] All security headers present!")
    print(f"\n{Theme.SUCCESS}[+] Scan completed!")

    filename = "report.json"
    try:
        with open(filename, "w") as jfile:
            json.dump(scan_results, jfile, indent=4)
        print(f"{Theme.SUCCESS}[+] Detailed report saved to {filename}")
    except Exception as e:
        print(f"{Theme.WARNING}[!] Error saving report: {e}")


def main():
    url = get_target_url()
    headers = fetch_headers(url)

    if headers:
        present, missing = check_security_headers(headers)
        display_results(url, present, missing)
    else:
        print(f"{Theme.WARNING}[-] Unable to fetch headers")
        exit()


if __name__ == "__main__":
    main()
