# Secrets Test

This is a sample application that has lots of (non-functioning) secrets committed to its source code to evaluate the effectiveness of secret detecting tools. It also includes a number of false positives to help determine how noisy a given tool is.

## Environment Variables

For security reasons, certain sensitive credentials must be provided as environment variables:

- `GCP_PRIVATE_KEY_ID` - The Google Cloud Platform private key ID
- `GCP_PRIVATE_KEY` - The Google Cloud Platform private key (in PEM format)
- `GCP_PRIVATE_KEY_ID_VAR` - Alternative GCP private key ID variable 
- `GCP_PRIVATE_KEY_VAR` - Alternative GCP private key variable

These environment variables should be set in a secure manner, and never committed to source control.