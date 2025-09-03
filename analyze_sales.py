from collections import Counter
import csv
import os
import locale


def load_sales(filename):
    products = {}  #ordbok dictionary
<<<<<<< HEAD
    all_products = []  #lista list

=======
 
>>>>>>> eb3ddf06ddacef72d9aa8f16f2cf920b9106c0d5
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            product = row['Product']
            sales = float(row['Sales'])
            
            all_products.append(product)
            
            if product in products:
                products[product] += sales
            else:
                products[product] = sales
                
    return all_products, products
                
<<<<<<< HEAD
def analyze_sales_data(all_products, products):    
    #TODO: Hitta den mest sålda produkten (TIPS! Använd Counter från collections)
    
    product_räknare = Counter(all_products)
    most_sold_product = product_räknare.most_common(1)[0]
    print(f"Mest sålda produkt:\"{most_sold_product}\", Antal:{most_sold_product[1]}")
    
    #TODO: Hitta den mest lukrativa produkten med max: max(products, key=products.get)
    most_lucrative_product = max(products, key=products.get)
    print("mest lukritiva:",most_lucrative_product)
    print("Hur mycket kostar den mest lukritiva:",products[most_lucrative_product])
=======
def analyze_sales_data(products):
        
    #TODO: Hitta den mest sålda produkten (TIPS! Använd Counter från collections)
    most_common_product = ("test", 1)

    
    #TODO: Hitta den mest lukrativa produkten med max: max(products, key=products.get)
    most_lucrative_product = 0
    
    print(f"Mest sålda produkt: {most_common_product[0]}, Antal: {most_common_product[1]}")
    print(f"Mest lukrativa produkt: \"{most_lucrative_product}\" med försäljning på {locale.currency(0,grouping=True)}") #TODO: BONUS: kan du skapa en funktion som skriver ut rätt formaterad valuta istället för detta?
>>>>>>> eb3ddf06ddacef72d9aa8f16f2cf920b9106c0d5


# Sätt språkinställning till svenska (Sverige) används för att skriva ut formaterad valuta
locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

os.system('cls')
all_products, products = load_sales('sales_data.csv')
analyze_sales_data(all_products, products)

