
# Lab 6: Securing Apache Web Server - 2

**Course:** CSE-478 - Introduction to Computer Security Lab

## Objective

To secure an Apache web server by implementing HTTP-to-HTTPS redirection, Basic Authentication, and MySQL-based authentication.

---

## Task 1: HTTP to HTTPS Redirection

### Objective
Automatically redirect HTTP requests to HTTPS to ensure encrypted communication.

### Procedure

1. Enabled Apache's rewrite module:

   ```bash
   sudo a2enmod rewrite
   ```

2. Edited the Apache virtual host configuration:

   ```bash
   sudo nano /etc/apache2/sites-available/example.com.conf
   ```

3. Added the following directives inside the HTTP virtual host:

   ```apache
   RewriteEngine On
   RewriteCond %{HTTPS} off
   RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]
   ```

4. Checked the configuration:

   ```bash
   sudo apache2ctl configtest
   ```

5. Restarted Apache:

   ```bash
   sudo systemctl restart apache2
   ```

### Testing

Command:

```bash
curl -I http://example.com
```

Result: `HTTP/1.1 301 Moved Permanently`

The response redirected the HTTP request to:

```text
https://example.com/
```

### Conclusion

HTTP requests were successfully redirected to HTTPS using Apache's mod_rewrite module.

---

## Task 2: Basic Authentication

### Objective
Restrict access to the website using username and password authentication.

### Procedure

1. Created the password file and first user:

   ```bash
   sudo htpasswd -c /etc/apache2/.htpasswd student
   ```

2. Added another user without overwriting the existing file:

   ```bash
   sudo htpasswd /etc/apache2/.htpasswd alice
   ```

3. Configured Basic Authentication inside the HTTPS virtual host:

   ```apache
   <Directory "/var/www/example.com/html">
       AuthType Basic
       AuthName "Restricted Content"
       AuthUserFile /etc/apache2/.htpasswd
       Require valid-user
   </Directory>
   ```

4. Checked the configuration and restarted Apache.

### Testing

Without credentials:

```bash
curl -k -I https://example.com
```

Result: `401 Unauthorized`

After entering valid credentials in the browser, access to the website was granted.

### Conclusion

Apache Basic Authentication was successfully configured using an `.htpasswd` file containing usernames and hashed passwords.

---

## Task 3: MySQL Authentication

### Objective

Configure Apache to authenticate website users using usernames and password hashes stored in a MySQL database.

### Step 1: Install Required Packages

```bash
sudo apt-get update
sudo apt-get install mysql-server
sudo apt-get install libaprutil1-dbd-mysql
```

### Step 2: Secure and Start MySQL

```bash
sudo mysql_secure_installation
sudo systemctl status mysql.service
```

MySQL was successfully installed and verified as running.

On this Ubuntu installation, the MySQL root account uses socket authentication, so the database was accessed using:

```bash
sudo mysql
```

### Step 3: Create Database and Table

```sql
CREATE DATABASE apache;

USE apache;

CREATE TABLE users (
    username VARCHAR(30) PRIMARY KEY,
    password VARCHAR(512) NOT NULL
);
```

### Step 4: Generate Password Hashes

Generated SHA password hashes using:

```bash
htpasswd -bns sammy REPLACE_WITH_SAMMY_PASSWORD
htpasswd -bns alice REPLACE_WITH_ALICE_PASSWORD
```

Inserted the generated hashes into the database:

```sql
INSERT INTO users (username, password) VALUES
('sammy', 'SAMMY_SHA_HASH'),
('alice', 'ALICE_SHA_HASH');
```

Verified the records using:

```sql
SELECT username, password FROM users;
```

Both users were successfully stored.

### Step 5: Create a Dedicated MySQL Account

Created a separate account for Apache instead of using the MySQL root account:

```sql
CREATE USER 'apacheauth'@'localhost'
IDENTIFIED BY 'YOUR_MYSQL_PASSWORD';

GRANT SELECT ON apache.users TO 'apacheauth'@'localhost';

FLUSH PRIVILEGES;
```

This account has read-only access to the users table.

### Step 6: Enable Apache Modules

```bash
sudo a2enmod dbd
sudo a2enmod authn_dbd
sudo a2enmod socache_shmcb
sudo a2enmod authn_socache
```

### Step 7: Configure Apache MySQL Authentication

Configured the HTTPS virtual host with:

```apache
DBDriver mysql
DBDParams "dbname=apache user=apacheauth pass=YOUR_MYSQL_PASSWORD"
DBDMin 4
DBDKeep 8
DBDMax 20
DBDExptime 300

<Directory "/var/www/example.com/html">
    AuthType Basic
    AuthName "My Server"
    AuthBasicProvider socache dbd
    AuthnCacheProvideFor dbd
    AuthnCacheContext my-server
    Require valid-user
    AuthDBDUserPWQuery "SELECT password FROM users WHERE username = %s"
</Directory>
```

The database password was replaced with a placeholder in the GitHub configuration copy.

### Step 8: Test Apache Configuration

```bash
sudo apache2ctl configtest
sudo systemctl restart apache2
```

Result: `Syntax OK`

### Step 9: Test Authentication

**Test 1: No credentials**

```bash
curl -k -I https://example.com
```

Result: `401 Unauthorized`

**Test 2: Valid Sammy credentials**

```bash
curl -k -I -u sammy:REPLACE_WITH_SAMMY_PASSWORD https://example.com
```

Result: `200 OK`

**Test 3: Valid Alice credentials**

```bash
curl -k -I -u alice:REPLACE_WITH_ALICE_PASSWORD https://example.com
```

Result: `200 OK`

**Test 4: Incorrect password**

```bash
curl -k -I -u sammy:wrongpassword https://example.com
```

Result: `401 Unauthorized`

### Conclusion

MySQL-based authentication was successfully implemented in Apache. Both registered users could access the website with valid credentials, while incorrect credentials were rejected.

---

## Overall Lab Conclusion

All three tasks were successfully completed:

1. HTTP-to-HTTPS redirection using mod_rewrite.
2. Basic Authentication using an `.htpasswd` file.
3. MySQL-based authentication using Apache DBD modules.

The tests confirmed that HTTPS redirection and both authentication mechanisms worked as expected.

