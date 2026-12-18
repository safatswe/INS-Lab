
# Task 2: Setting Up Apache Virtual Hosts

## 1. Apache Service Management

Commands used to manage the Apache web server:

```bash
sudo systemctl stop apache2
sudo systemctl start apache2
sudo systemctl restart apache2
sudo systemctl reload apache2
sudo systemctl disable apache2
sudo systemctl enable apache2
sudo systemctl status apache2
```

## 2. Creating the First Virtual Host: example.com

Create the website directory:

```bash
sudo mkdir -p /var/www/example.com/html
sudo chown -R $USER:$USER /var/www/example.com/html
sudo chmod -R 755 /var/www/example.com
```

Create the website file:

```bash
nano /var/www/example.com/html/index.html
```

The page displays:

**Success! The example.com server block is working!**

Create the Apache configuration:

```bash
sudo nano /etc/apache2/sites-available/example.com.conf
```

Configuration:

```apache
<VirtualHost *:80>
    ServerAdmin admin@example.com
    ServerName example.com
    ServerAlias www.example.com
    DocumentRoot /var/www/example.com/html
    ErrorLog ${APACHE_LOG_DIR}/error.log
    CustomLog ${APACHE_LOG_DIR}/access.log combined
</VirtualHost>
```

Enable the site:

```bash
sudo a2ensite example.com.conf
```

## 3. Creating the Second Virtual Host: anothervhost.com

Create the website directory:

```bash
sudo mkdir -p /var/www/anothervhost.com/html
sudo chown -R $USER:$USER /var/www/anothervhost.com/html
sudo chmod -R 755 /var/www/anothervhost.com
```

Create its HTML page and Apache configuration:

```bash
sudo nano /var/www/anothervhost.com/html/index.html
sudo nano /etc/apache2/sites-available/anothervhost.com.conf
```

The configuration uses:

```apache
<VirtualHost *:80>
    ServerName anothervhost.com
    ServerAlias www.anothervhost.com
    DocumentRoot /var/www/anothervhost.com/html
    ErrorLog ${APACHE_LOG_DIR}/error.log
    CustomLog ${APACHE_LOG_DIR}/access.log combined
</VirtualHost>
```

Enable the second site:

```bash
sudo a2ensite anothervhost.com.conf
```

## 4. Disable the Default Website

```bash
sudo a2dissite 000-default.conf
```

## 5. Test Apache Configuration

```bash
sudo apache2ctl configtest
sudo apache2ctl -S
sudo systemctl restart apache2
```

Configuration test result: `Syntax OK`

## 6. Configure Local Domain Names

Ubuntu `/etc/hosts`:

```text
127.0.0.1 example.com www.example.com webserverlab.com
127.0.0.1 anothervhost.com www.anothervhost.com
```

Windows hosts file:

```text
C:\Windows\System32\drivers\etc\hosts
```

Added:

```text
127.0.0.1 example.com
127.0.0.1 anothervhost.com
```

Flushed the Windows DNS cache:

```cmd
ipconfig /flushdns
```

## 7. Test the Websites

```bash
curl http://example.com
curl http://anothervhost.com
```

Both virtual hosts returned their respective HTML pages successfully.

## 8. Important Apache Directories and Files

| Path | Purpose |
|---|---|
| `/var/www/html` | Default website directory |
| `/etc/apache2/` | Main Apache configuration directory |
| `/etc/apache2/apache2.conf` | Main configuration file |
| `/etc/apache2/ports.conf` | Port configuration |
| `/etc/apache2/sites-available/` | Available virtual host configurations |
| `/etc/apache2/sites-enabled/` | Enabled virtual hosts |
| `/etc/apache2/mods-available/` | Available modules |
| `/etc/apache2/mods-enabled/` | Enabled modules |
| `/var/log/apache2/` | Apache log files |

## Result

Successfully configured and tested two Apache virtual hosts: `example.com` and `anothervhost.com`.
