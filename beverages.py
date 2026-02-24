# import flask 
from flask import *
import pymysql
import os

# initialize the app 
app=Flask(__name__)

app.config["UPLOAD_FOLDER"]='static/images'

# difine your route/endpoint 
@app.route("/api/signup",methods=["POST"])
# define your function to sighup
def signup():
    # get user inputs from the form 
    username=request.form["username"]
    email=request.form["email"]
    password=request.form["password"]
    phone=request.form["phone"]

    # establish connection to the database 
    connection= pymysql.connect(host="localhost", user="root", password="", database="mbunisokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql to insert 
    sql="insert into users(username, email, password, phone) values(%s, %s, %s, %s)"
    # define your data 
    # nb: comes from step three 
    data=(username, email, password, phone)

    # execute/run query 
    cursor.execute(sql, data)

    # commit/save changes 
    connection.commit()

    # give response to the user
    return jsonify({"message":"signup successful"})


# signin/login
# define the route/endpoint
@app.route("/api/signin", methods=["POST"])

# define your function to signin
def signin():

    # get user inputs from the form 
    email=request.form["email"]
    password=request.form["password"]

    # establish connection to the database
    connection=pymysql.connect(host="localhost", user="root", password="", database="mbunisokogarden")

    # define your cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    
    # define sql to select 
    sql="select * from users where email=%s and password=%s"

    # define your data 
    data=(email, password)

    # execute/run query
    cursor.execute(sql, data)

    # check if users exist
    # if user does not exist we get zero rows
    # if user exist fetch user and return a response to the user 
    if cursor.rowcount==0:
        return jsonify({"message":"login failed"})
    else:
        user=cursor.fetchone()
        return jsonify({"message":"login success", "user":user})


# add products
# define route
@app.route("/api/addproduct", methods=["POST"])

# define the function to add products
def products():

    # get the product inputs from the form 
    product_name=request.form["product_name"]
    product_description=request.form["product_description"]
    product_cost=request.form["product_cost"]
    product_photo=request.files["product_photo"]

    # define file name 
    filename=product_photo.filename

    # define where image will be saved
    photopath=os.path.join(app.config["UPLOAD_FOLDER"], filename)

    # save the image 
    product_photo.save(photopath)
    

    # connect to the database
    connection=pymysql.connect(host="localhost", user="root", password="", database="mbunisokogarden")

    # define cursor 
    cursor=connection.cursor()

    # define sql to insert 
    sql="insert into product_details (product_name, product_description, product_cost, product_photo) values(%s, %s, %s, %s)"
    # define data 
    data=(product_name, product_description, product_cost, filename)

    # execute/run query
    cursor.execute(sql, data)

    # save changes/ commit
    connection.commit()

    # respond to users
    return jsonify({"message:" :"product added successful"})


# fetch/get products 
# define your route/endepoint
@app.route("/api/getproducts")
# define your function 

def getproducts():
    # connection to do 
    connection=pymysql.connect(host="localhost", user='root', password="", database="mbunisokogarden")

    # define your cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)

    # sql to select
    sql="select*from product_details"

    # execute/run query
    cursor.execute(sql)

    # fetch all products
    allproducts=cursor.fetchall()

    # return all the products 
    return jsonify(allproducts)



# beverages
# define route
@app.route("/api/beverages", methods=["POST"])

# define the function to add products
def beverages():

    # get the product inputs from the form 
    bev_name=request.form["bev_name"]
    brand=request.form["brand"]
    volume=request.form["volume"]
    expiry_date=request.form["expiry_date"]
    price=request.form["price"]
    stock=request.form["stock"]
    photo=request.files["photo"]

    # define file name 
    filename=photo.filename

    # define where image will be saved
    photopath=os.path.join(app.config["UPLOAD_FOLDER"], filename)

    # save the image 
    photo.save(photopath)
    

    # connect to the database
    connection=pymysql.connect(host="localhost", user="root", password="", database="mbunisokogarden")

    # define cursor 
    cursor=connection.cursor()

    # define sql to insert 
    sql="insert into beverages (bev_name, brand, volume, expiry_date, price, stock, photo) values(%s, %s, %s, %s, %s, %s, %s)"
    # define data 
    data=(bev_name, brand, volume, expiry_date, price, stock, filename)

    # execute/run query
    cursor.execute(sql, data)

    # save changes/ commit
    connection.commit()

    # respond to users
    return jsonify({"message:" :"beverage added successful"})













# run application
app.run(debug=True)

