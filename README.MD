# Secrets Test

This is a sample application that has lots of (non-functioning) secrets committed to its source code to evaluate the effectiveness of secret detecting tools. It also includes a number of false positives to help determine how noisy a given tool is.

## Security Fixes Applied

This application has been updated with security improvements to address multiple vulnerabilities:

- **Debug mode disabled** to prevent information disclosure
- **Hardcoded credentials removed** and replaced with environment variables
- **Security headers added** (CSP, HSTS, X-Frame-Options, etc.)
- **Secure session configuration** implemented
- **HTTPS enforcement** enabled

See [SECURITY.md](SECURITY.md) for detailed information about security improvements.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your actual configuration
   ```

3. Run the application:
   ```bash
   python main.py
   ```

## Important Notes

- Never commit the `.env` file to version control
- Always use HTTPS in production
- Keep all dependencies updated
- Review and follow security best practices in [SECURITY.md](SECURITY.md)