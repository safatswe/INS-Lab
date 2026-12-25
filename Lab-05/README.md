# Lab 5: Securing Apache Web Server

**Course:** CSE-478 - Introduction to Computer Security

## Objective
To secure Apache web servers using SSL/TLS and digital certificates issued by a self-created Certificate Authority (CA).

## Tasks Completed

### Task 1: Become a Certificate Authority
- Configured OpenSSL as a Certificate Authority.
- Created a self-signed Root CA certificate.
- Generated private keys and CSRs for `example.com` and `webserverlab.com`.
- Signed both server certificates using the Root CA.
- Combined server certificates and private keys for OpenSSL testing.
- Imported the Root CA certificate into the Windows trusted root certificate store.
- Tested HTTPS using the OpenSSL test server on port 4433.

### Task 3: Deploy HTTPS in Apache
- Enabled the Apache SSL module.
- Configured HTTPS virtual hosts for both websites.
- Installed the server certificates and private keys in Apache's SSL directory.
- Restarted Apache and verified the virtual host configuration.
- Successfully accessed both websites through HTTPS.

## Test Results

| Website | Result |
|---|---|
| https://example.com | Successful |
| https://webserverlab.com | Successful |

## Tools and Technologies
- Ubuntu 26.04.1 LTS (WSL)
- Apache HTTP Server
- OpenSSL
- SSL/TLS
- Google Chrome

## Folder Structure
- `configs/` - OpenSSL and Apache configuration files.
- `certificates/` - Root CA certificate, server certificates, and CSRs.
- `ca-database/` - Certificate Authority database files.

## Security Note
Private keys are excluded from this repository. Never share or upload CA or server private keys.

## Conclusion
Successfully configured a Certificate Authority, generated and signed server certificates, and deployed HTTPS for two Apache virtual hosts.
