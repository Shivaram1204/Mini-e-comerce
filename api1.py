from fastapi import FastAPI
app = FastAPI()


products = [[
    # Electronics
    {"id": "e101", "category": "Electronics", "product": "Laptop", "quantity": 10, "price": 50000},
    {"id": "e102", "category": "Electronics", "product": "Mouse", "quantity": 25, "price": 800},
    {"id": "e103", "category": "Electronics", "product": "Keyboard", "quantity": 15, "price": 1500},
    {"id": "e104", "category": "Electronics", "product": "Headphones", "quantity": 20, "price": 2500},
    {"id": "e105", "category": "Electronics", "product": "Monitor", "quantity": 8, "price": 12000}],

    # Clothing
    [{"id": "c101", "category": "Clothing", "product": "T Shirt", "quantity": 30, "price": 700},
    {"id": "c102", "category": "Clothing", "product": "Jeans", "quantity": 20, "price": 1500},
    {"id": "c103", "category": "Clothing", "product": "Jacket", "quantity": 12, "price": 2500},
    {"id": "c104", "category": "Clothing", "product": "Shoes", "quantity": 18, "price": 3000},
    {"id": "c105", "category": "Clothing", "product": "Cap", "quantity": 25, "price": 500}],

    # Grocery
    [{"id": "g101", "category": "Grocery", "product": "Rice", "quantity": 50, "price": 60},
    {"id": "g102", "category": "Grocery", "product": "Wheat", "quantity": 40, "price": 50},
    {"id": "g103", "category": "Grocery", "product": "Sugar", "quantity": 35, "price": 45},
    {"id": "g104", "category": "Grocery", "product": "Cooking Oil", "quantity": 25, "price": 150},
    {"id": "g105", "category": "Grocery", "product": "Milk", "quantity": 30, "price": 60}],

    # Books
    [{"id": "b101", "category": "Books", "product": "Python Programming", "quantity": 15, "price": 600},
    {"id": "b102", "category": "Books", "product": "Data Structures", "quantity": 10, "price": 550},
    {"id": "b103", "category": "Books", "product": "Machine Learning", "quantity": 12, "price": 800},
    {"id": "b104", "category": "Books", "product": "Web Development", "quantity": 8, "price": 700},
    {"id": "b105", "category": "Books", "product": "Database Basics", "quantity": 10, "price": 500}]
]

@app.get("/")
def home():
    return products


# // for view by product id
@app.get("/products/{prod_id}")
def view(prod_id:str):
    for i in products:
        for j in i[0:]:
            if prod_id.lower() == j['id'] or prod_id.title() ==j['product']:
                return (j)

    return {"Message":"Nothing found"}

# // for seeing the items by catagory

@app.get("/catagary/{cat}")
def cata(cat:str):
    cate=[]
    for i in products:
        for j in i:
            if cat.title() == j['category']:
                cate.append(j)
    return cate
    #return ("🥺sorry, your entered item is Not found")

## // for quantity a like a product is delevered value is taken to decrease
@app.put('/reduce/{num1}/{reduce}')
def reduce(reduce:str,num1:int,):
    for i in products:
        for j in i:
            if reduce.title() == j['product'] or reduce == j['id']:
                if num1<=j['quantity'] and num1>0:
                    j['quantity']=j['quantity']-num1
                    return (f"quantity is updated, of product & quantity = {j['product']},{j['quantity']} ,price = {j['price']}")
                return (f'quantity is not decreased as the quantity of the product is less then the given number to delivery')

# // for adding the products which are available in the data

@app.put('/add/{num2}/{add}')
def add(add:str,num2:int):
    for i in products:
        for j in i:
            if add.title() == j["product"]:
                if num2>0:
                    j['quantity'] = j['quantity']+num2
                    return (f"qunatity added succesfully to the product {j['product']}, Quantity = {j['quantity']}, price = {j['price']}")
                return ("🥺sorry you have entered wrong number to add")
    return ("🥺sorry you have entered wrong product to add")
@app.put('/add/{num2}/{add}/{cata}')
def catag(cata:str,add:str,num2:int):
    for i in products:
        for j in i:
            if cata.title() == j['category']:
                if add.title() == j["product"]:
                    if num2>0:
                        j['quantity'] = j['quantity']+num2
                        return (f"qunatity added succesfully to the product {j['product']}, Quantity = {j['quantity']}, price = {j['price']}")
                    return ("🥺sorry you have entered wrong number to add")
    return ("🥺sorry you have entered category not found in the data")

# // adding the elemets which are not in hte list like new catagary of items
@app.post('/adding{add}/{id}/{category}/{product}/{quantity}/{price}')
def newcatag(add:bool,id:str,category:str,product:str,quantity:int,price:int):
    a=id
    if add == True:
        new_cat=[{"id": id.lower(), "category": category.title(), "product": product.title(), "quantity": quantity, "price": price}]
        products.append(new_cat)
        p=a[0]
        z=int(a[1:])+1
        c=str(z)
        a=p+c
        return ({'Message':'new category is added'},new_cat)



    
# // creating the order block for ordering the items
orders = []
order_id = 1
@app.post('/orders/{search}/{quant}/{yes_or_no}')
def order(search:str,quant:int,yes_or_no:bool):
    global order_id
    for i in products:
        for j in i:
            if search == j['product'] or search == j['id']:
                if quant <= j['quantity']:
                    if yes_or_no == True:
                        ord = {'ord_id':order_id,
                            'product_id':j['id'],
                            'product':j['product'],
                            'price':j['price']*quant,
                            'selected_quantity':quant,
                            'status':'Pending'}
                        order_id=order_id+1
                        orders.append(ord)
                        return {"message":'your order is placed',
                                'order':ord}
                    if yes_or_no == False:
                        return {"Message": "🫶Thank you for visiting us, We would love to see you back again and order our 🛒products✨."}
@app.get('/{show}')
def show(show:bool):
    if show == True:
        return orders

@app.get('/order/{id}')
def orderid(id:int):
    for i in orders:
        if id == i['ord_id']:
            return i
    return {'Not found':'😰Your entered order id is not found in our data, kindly check your order id and get status of your order😊',
                    'Thankyou':'🙏 You are best coustomer amoung us'}

# // for delivery done or not 
@app.put('/delivery/{del_ord_id}/{yes_or_no}')
def delivery(del_ord_id:int,yes_or_no:bool):
    for i in orders:
        for j in products:
            for z in j:
                if del_ord_id == i['ord_id']:
                    if yes_or_no == True:
                        i['status']='Delivered'
                        z['quantity']=z['quantity']-i['selected_quantity']
                        return{'Order id = ':i['ord_id'],'Product = ':i['product'],'Price = ':i['price'],'Qunatity = ':i['selected_quantity'],'Status = ':i['status']}
                    elif yes_or_no==False:
                        i['status']='cancelled'
                        return {'message':'😔you order is cancelled'}
                
# to-do --->  total sales,total orders , total back orders,
@app.get('/total/')
def repo():
    total_money = 0
    total_deliveries = 0
    total_cancelled = 0
    total_pending = 0
    for i in orders:
        if i['status'] == 'Delivered':
            total_money = total_money + i['price']
            total_deliveries = total_deliveries + 1
        elif i['status'] == 'Cancelled':
            total_cancelled = total_cancelled + 1
        elif i['status'] == 'Pending':
            total_pending = total_pending + 1
    return {
        "Total Orders": len(orders),
        "Total Delivered Orders": total_deliveries,
        "Total Cancelled Orders": total_cancelled,
        "Total Pending Orders": total_pending,
        "Total Money Received": total_money
    }
@app.delete('/delete{dele}')
def dele(dele:str):
    for i in products:
        for j in i:
            if dele.title()==j['product'] or dele==j['id']:
                i.remove(j)
                return {"Message": "Product deleted successfully",
                    "Deleted Product": j}
    return {"Message": "Product not found"}

    