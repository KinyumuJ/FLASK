# import flask
from flask import * 

# initialize the app
app= Flask(__name__)

# define your route/endpoint 
@app.route("/api/home")
# define function 
def home():
    return jsonify({"message":"welcome home"})

# products
@app.route("/api/products")
def products():
    return jsonify({"message":"welcome to our products"})

#services
@app.route("/api/services")
def services():
    return jsonify({"message":"welcome to our services"})

# contact 
@app.route("/api/contact")
def contact():
    return jsonify({"message":"welcome to our contact"})

#shopping
@app.route("/api/shopping")
def shopping():
    return jsonify({"message":"welcome to our shopping"})

#groceries
@app.route("/api/groceries")
def groceries():
    return jsonify({"message":"welcome to our gloceries"})


# addition 
@app.route("/api/addition", methods=["POST"])
def addition():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int (num1) +int (num2)
    return jsonify({"sum": answer})

#subtraction
@app.route("/api/subtraction", methods=["POST"])
def subtraction():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer= int(num1)-int(num2)
    return jsonify({"subtraction": answer})

# division 
@app.route("/api/division", methods=["POST"])
def division():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer= int(num1)/int(num2)
    return jsonify({"division": answer})

# multiplication
@app.route("/api/multiplication", methods=["POST"])
def multilication():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer= int(num1)*int(num2)
    return jsonify({"multiplication": answer})

# simple interest
@app.route("/api/simpleinterest", methods=["post"])
def simpleintrest():
    p=request.form["p"]
    r=request.form["r"]
    t=request.form["t"]
    answer=int(p)*int(r)*int(t)
    return jsonify({"simpleinterest":answer})





# run the application
app.run(debug=True)
import pymysql
import os

# beverages
# define route
@app.route("/api/beverages", methods=["POST"])

# define the function to add products
def products():

    # get the product inputs from the form 
    bev_name=request.form["bev_name"]
    brand=request.form["brand"]
    volume=request.form["volume"]
    expiry_date=request.files["expiry_date"]
    price=request.form["price"]
    stock=request.form["stock"]
    photo=request.form["photo"]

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
    sql="insert into product_details (product_name, product_description, product_cost, product_photo) values(%s, %s, %s, %s)"
    # define data 
    data=(bev_name, brand, volume, expiry_date, price, stock, filename)

    # execute/run query
    cursor.execute(sql, data)

    # save changes/ commit
    connection.commit()

    # respond to users
    return jsonify({"message:" :"beverage added successful"})


