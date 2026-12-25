# Lab 5 Report: Securing Apache Web Server

**Course:** CSE-478 - Introduction to Computer Security  
**Lab:** 05  
**Title:** Securing Apache Web Server

---

## 1. Objective

The objective of this lab was to secure Apache web servers using SSL/TLS and digital certificates. We created our own Certificate Authority (CA), generated server certificates, and configured Apache to support HTTPS.

## 2. Task 1: Become a Certificate Authority

### 2.1 Configure OpenSSL

Copied the default OpenSSL configuration:

```bash
cp /usr/lib/ssl/openssl.cnf ~/Lab-05/openssl.cnf
