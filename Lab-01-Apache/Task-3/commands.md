# Task 3: Hosting Dynamic Websites Using HTML and JavaScript

## 1. Introduction

In this task, two dynamic websites were developed using HTML and JavaScript and deployed on two different Apache virtual hosts.

## 2. Website 1: Simple Calculator

**Domain:** `http://example.com`

**Features:**
- Accepts two numbers.
- Provides four operations: Addition, Subtraction, Multiplication and Division.
- Uses JavaScript to calculate the result.
- Prevents division by zero.

**HTML Form Inputs:**
- First Number
- Second Number
- Operation

**JavaScript Functionality:**

The JavaScript code:
1. Captures the form submission.
2. Reads both numbers and the selected operation.
3. Performs the selected calculation.
4. Displays the result on the webpage without reloading it.

**Example Test:**

- First Number: 20
- Second Number: 10
- Operation: Addition
- Expected Result: 30

## 3. Website 2: Student Result Calculator

**Domain:** `http://anothervhost.com`

**Features:**
- Accepts student name.
- Accepts marks for two subjects.
- Calculates total marks.
- Calculates average marks.
- Displays Pass or Fail.

**JavaScript Functionality:**

The JavaScript code:
1. Captures the form submission.
2. Reads the student's name and subject marks.
3. Calculates total and average marks.
4. Checks whether both subject marks are at least 40.
5. Displays the student's result without reloading the webpage.

**Example Test:**

- Student Name: Safat
- Subject 1: 80
- Subject 2: 70
- Total: 150
- Average: 75
- Result: Pass

## 4. Deploying the Websites

The websites were copied to their respective Apache document root directories:

```bash
sudo cp dynamic-websites/calculator/index.html /var/www/example.com/html/index.html

sudo cp dynamic-websites/student-result/index.html /var/www/anothervhost.com/html/index.html
```

Restart Apache:

```bash
sudo systemctl restart apache2
```

## 5. Testing

Both websites were tested using Windows Google Chrome.

| Website | Domain | Status |
|---|---|---|
| Simple Calculator | example.com | Working |
| Student Result Calculator | anothervhost.com | Working |

Both forms successfully processed user inputs and displayed the correct JavaScript results.

## Result

Successfully developed and deployed two dynamic websites using HTML and JavaScript on separate Apache virtual hosts.
