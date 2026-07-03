# Browser Automation Python

A browser automation project built with **Python** and **Patchright** that simulates a complete user purchase flow on the [SauceDemo](https://www.saucedemo.com/) website.

This project was developed as a study case for browser automation and web interaction and also to satisfy my curiosity.

---

## 📖 About

The script automates an end-to-end purchase workflow by controlling a Chromium browser programmatically.

The automation performs the following actions:

- Opens the browser
- Navigates to SauceDemo
- Logs in using a test account
- Adds a product to the shopping cart
- Proceeds through the checkout process
- Confirms the purchase
- Logs out
- Captures screenshots throughout the execution

This project demonstrates how browser automation tools can interact with modern web applications just like a real user.

---

## ✨ Features

- Automated browser control
- User authentication
- Product selection
- Shopping cart validation
- Checkout automation
- Purchase confirmation
- Logout automation
- Screenshot generation for every major step
- Assertions to validate application behavior

---

## 🛠 Tech Stack

- Python 3
- Patchright
- Chromium

---

## 📂 Project Structure

```text
browser-automation-python/
│
├── screenshots/
│   ├── page-01-login.png
│   ├── page-02-login-filled.png
│   ├── page-03-products.png
│   ├── ...
│
├── automation.py
└── README.md
```
