# Task 1: Setting up an Apache Web Server

## 1. Update package information
sudo apt update

Purpose: Updates Ubuntu's package information.

## 2. Install Apache
sudo apt install apache2

Purpose: Installs the Apache web server.

## 3. Check Apache service
sudo systemctl status apache2

Result: Apache service was active (running).

## 4. Test Apache from terminal
curl http://localhost

Result: Apache Ubuntu Default Page HTML was returned.

## 5. Install UFW
sudo apt install ufw

Purpose: Installs Uncomplicated Firewall.

## 6. Check available firewall profiles
sudo ufw app list

Result:
- Apache
- Apache Full
- Apache Secure

## 7. Check firewall status
sudo ufw status

Result: Status: inactive

Note: UFW was not activated.

## Conclusion
Apache was successfully installed and tested on Ubuntu.
The default Apache webpage was accessible through localhost.
