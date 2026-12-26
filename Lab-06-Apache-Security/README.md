# Lab 6: Securing Apache Web Server - 2

**Course:** CSE-478 - Introduction to Computer Security Lab

## Overview

This lab focuses on securing an Apache web server using HTTPS
redirection and two authentication mechanisms.

## Tasks

### Task 1: HTTP to HTTPS Redirection
- Enabled Apache mod_rewrite.
- Configured HTTP requests to redirect to HTTPS.
- Tested the redirection using curl.

### Task 2: Basic Authentication
- Created a password file using htpasswd.
- Added multiple users.
- Configured Apache Basic Authentication.
- Tested authentication through HTTPS.

### Task 3: MySQL Authentication
- Installed MySQL Server and the Apache MySQL DBD driver.
- Created the apache database and users table.
- Generated SHA password hashes using htpasswd.
- Inserted user credentials into MySQL.
- Created a dedicated MySQL account for Apache.
- Enabled Apache DBD authentication modules.
- Configured Apache to authenticate users through MySQL.
- Tested valid and invalid credentials.

## Directory Structure

```text
Lab-06-Apache-Security/
├── README.md
├── REPORT.md
└── configs/
    └── example.com.conf
