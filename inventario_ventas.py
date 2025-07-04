# Import datetime to record sale date and time
from datetime import datetime

# Inventory dictionary with initial products
inventary = {
    'almonds nuthos': {'title': 'almonds nuthos', 'author': 'nuthos', 'category': 'snacks', 'price': 9490, 'stock': 2},
    'chicken wings': {'title': 'chicken wings', 'author': 'brasset', 'category': 'frozen', 'price': 15700, 'stock': 24},
    'little angels oil': {'title': 'little angels oil', 'author': 'little angels', 'category': 'baby', 'price': 8990, 'stock': 47},
    'king brilliant white': {'title': 'king brilliant white', 'author': 'brilla king', 'category': 'home toilet', 'price': 2900, 'stock': 280},
    'arequipe latti': {'title': 'arequipe latti', 'author': 'little', 'category': 'dairy', 'price': 4490, 'stock': 87}
}

# List to store sale records
sales = []

# Function to add a product to inventory
def add_product():
    while True:
        product = input("Nombre del producto: ").strip().lower()
        if product == "":
            print("Debe ingresar un nombre.")
        elif product in inventary:
            print("El producto ya existe.")
        else:
            break

    # Request author
    while True:
        author = input("Autor: ").strip()
        if author == "":
            print("Debe ingresar un autor.")
        else:
            break

    # Request category
    while True:
        category = input("Categoría: ").strip()
        if category == "":
            print("Debe ingresar una categoría.")
        else:
            break

    # Request and validate price
    while True:
        try:
            price = float(input("Precio: "))
            if price <= 0:
                print("Debe ingresar un valor mayor a 0.")
            else:
                break
        except:
            print("Debe ingresar un número válido.")

    # Request and validate stock
    while True:
        try:
            stock = int(input("Stock: "))
            if stock < 0:
                print("Stock no puede ser negativo.")
            else:
                break
        except:
            print("Debe ingresar un número entero.")

    # Add product to inventory
    inventary[product] = {'title': product, 'author': author, 'category': category, 'price': price, 'stock': stock}
    print("Producto añadido.")

# Function to consult a product
def consult_product():
    while True:
        product = input("Producto a consultar: ").strip().lower()
        if product == "":
            print("Debe ingresar un nombre.")
        elif product in inventary:
            p = inventary[product]
            print(f"{p['title']} | Autor: {p['author']} | Categoría: {p['category']} | Precio: {p['price']} | Stock: {p['stock']}")
            break
        else:
            print("Producto no encontrado.")

# Function to remove a product
def remove_product():
    while True:
        product = input("Producto a eliminar: ").strip().lower()
        if product == "":
            print("Debe ingresar un nombre.")
        elif product in inventary:
            del inventary[product]
            print("Producto eliminado.")
            break
        else:
            print("Producto no encontrado.")

# Function to register a sale
def register_sale():
    while True:
        customer = input("Nombre del cliente: ").strip()
        if customer == "":
            print("Debe ingresar nombre.")
        else:
            break

    while True:
        product = input("Producto vendido: ").strip().lower()
        if product == "":
            print("Debe ingresar nombre.")
        elif product not in inventary:
            print("Producto no encontrado.")
        else:
            break

    while True:
        try:
            quantity = int(input("Cantidad: "))
            if quantity <= 0:
                print("Cantidad debe ser mayor a 0.")
            elif quantity > inventary[product]['stock']:
                print("Stock insuficiente.")
            else:
                break
        except:
            print("Debe ingresar un número entero.")

    while True:
        try:
            discount = float(input("Descuento (0 si no aplica): "))
            if discount < 0:
                print("No puede ser negativo.")
            else:
                break
        except:
            print("Debe ingresar un número válido.")

    # Calculate totals
    price = inventary[product]['price']
    total = price * quantity
    discount_value = (total * discount) / 100
    net_total = total - discount_value

    # Update stock
    inventary[product]['stock'] -= quantity

    # Register date and sale data
    sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sales.append({'customer': customer, 'product': product, 'quantity': quantity,
                  'author': inventary[product]['author'], 'total': total,
                  'net_total': net_total, 'date': sale_date})

    print(f"Venta registrada el {sale_date}.")

# Function to show top 3 best-selling products
def top_3_products():
    if not sales:
        print("Sin ventas.")
        return
    counter = {}
    for sale in sales:
        p = sale['product']
        counter[p] = counter.get(p, 0) + sale['quantity']
    top = sorted(counter.items(), key=lambda x: x[1], reverse=True)[:3]
    print("Top 3 productos más vendidos:")
    for p, q in top:
        print(f"{p}: {q} unidades")

# Function to show sales by author
def sales_by_author():
    if not sales:
        print("Sin ventas.")
        return
    authors = {}
    for sale in sales:
        a = sale['author']
        authors[a] = authors.get(a, 0) + sale['net_total']
    print("Ventas por autor:")
    for a, total in authors.items():
        print(f"{a}: {round(total, 2)}")

# Function to show total income
def total_income():
    if not sales:
        print("Sin ventas.")
        return
    gross = sum(s['total'] for s in sales)
    net = sum(s['net_total'] for s in sales)
    print(f"Ingreso bruto: {round(gross, 2)}")
    print(f"Ingreso neto: {round(net, 2)}")

# Function to calculate total inventory value
def inventory_value():
    total = sum(p['price'] * p['stock'] for p in inventary.values())
    print(f"Valor inventario: {round(total, 2)}")

# Main menu
def main_menu():
    while True:
        print("\nMENÚ PRINCIPAL")
        print("1. Añadir producto")
        print("2. Consultar producto")
        print("3. Eliminar producto")
        print("4. Registrar venta")
        print("5. Top 3 productos vendidos")
        print("6. Ventas por autor")
        print("7. Ingresos totales")
        print("8. Valor inventario")
        print("9. Salir")

        option = input("Opción: ").strip()

        if option == '1':
            add_product()
        elif option == '2':
            consult_product()
        elif option == '3':
            remove_product()
        elif option == '4':
            register_sale()
        elif option == '5':
            top_3_products()
        elif option == '6':
            sales_by_author()
        elif option == '7':
            total_income()
        elif option == '8':
            inventory_value()
        elif option == '9':
            print("Saliendo del sistema.")
            break
        else:
            print("Opción inválida.")

# Start the program
main_menu()