# 📚 Inventory and Sales Management System — Python Console

## 📌 Description
A console-based inventory and sales management system developed in Python. It uses dictionaries and lists to manage products and sales data, and the `datetime` library to register the date and time of each sale.

This system includes full input validations with:
- Looped input validation (repeating until the user provides a correct value)
- Uppercase and lowercase control using `.lower()` on product names
- Numeric type checks for prices, stock, quantity, and discounts
- Bilingual handling: English comments for developers and Spanish messages for users

---

## 📦 Features

### 📦 Inventory Management
- Add new products with name, author, category, price, and stock.
- Consult product details by exact name (case insensitive).
- Remove products from inventory.
- Calculate total value of all products in stock.

### 💰 Sales Registration
- Register sales with customer name, product, quantity, and optional discount.
- Validate available stock before selling.
- Prevent empty fields and invalid data types.
- Loop input prompts until values are correct.
- Automatically update stock after each sale.
- Record sale date and time using `datetime`.

### 📊 Reports
- Display top 3 best-selling products.
- Show total sales grouped by product author.
- Show gross and net income values.

---

## 📋 Requirements
- Python 3.x  
- Standard `datetime` library  
- Console (Terminal)

---

## 📖 How to Use
Save the `.py` file and run it from your terminal:

```bash
python inventario_ventas.py
```

---

## ✍️ Autor

**Vanessa Gómez**