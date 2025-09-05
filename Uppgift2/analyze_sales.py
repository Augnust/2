import csv
import os
import locale
from collections import Counter




def load_sales(filename):
    products = {}  #ordbok dictionary
<<<<<<< HEAD
    list_products = []
    
=======
 
>>>>>>> eb3ddf06ddacef72d9aa8f16f2cf920b9106c0d5
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            product = row['Product']
            sales = float(row['Sales'])
            
            print(product)
            list_products.append(product)
            
            if product in products:
                products[product] += sales
            else:
                products[product] = sales
                
    return list_products, products
                
<<<<<<< HEAD
def analyze_sales_data(list_products,products):    
    #TODO: Hitta den mest sålda produkten (TIPS! Använd Counter från collections) det kommer inte gå att använda products tror jag... 
    counter = Counter(list_products)
    most_common_product = counter.most_common(1)[0]
    
=======
def analyze_sales_data(products):
        
    #TODO: Hitta den mest sålda produkten (TIPS! Använd Counter från collections)
    most_common_product = ("test", 1)

>>>>>>> eb3ddf06ddacef72d9aa8f16f2cf920b9106c0d5
    
    

    
    #TODO: Hitta den mest lukrativa produkten med max: max(products, key=products.get)
    most_lucrative_product = max(products, key=products.get)
    
    print(f"Mest sålda produkt: {most_common_product[0]}, Antal: {most_common_product[1]}")
    print(f"Mest lukrativa produkt: \"{most_lucrative_product}\" med försäljning på {locale.currency(0,grouping=True)}") #TODO: BONUS: kan du skapa en funktion som skriver ut rätt formaterad valuta istället för detta?


# Sätt språkinställning till svenska (Sverige) används för att skriva ut formaterad valuta
locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

os.system('cls')
list_products,products = load_sales('Uppgift2/sales_data.csv')

print(products)
analyze_sales_data(list_products,products)

