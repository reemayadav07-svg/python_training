"""
We created 3 REST-APIs in this program,
If we run this program, we can access below 3 REST-APIs

http://127.0.0.1:5000/myrestapi1
http://127.0.0.1:5000/myrestapi2
http://127.0.0.1:5000/myrestapi3
"""

"""
Python for web development
    - Developing websites
    - Developing REST-APIs
    - Developing Microservices
"""

"""
Documentation:

flask: https://pypi.org/project/Flask/
fastapi: https://pypi.org/project/fastapi/
DJango: https://pypi.org/project/Django/
            https://www.django-rest-framework.org/api-guide/authentication/
"""

"""
We have many web frameworks, Few 

flask # small
django # MVT(Model View Template) architecture
fastapi # small

many more
"""

"""
Example to understand term API

Suppose, if we want to provide access to our database with others/public
then
how we can provide access to our database with others/public?

OPTION-1: We can create separate credentials with restricted permissions
and share with others/public.
    # THIS OPTION IS VERY MUCH LIMITED
"""

"""
We got 2 solutions
1. SOAP: Simple Object Access Protocol
2. REST: REpresentational State Transfer

Both are called architectures/design/styles
Both tells how we can provide access to our database with others/public

Both tells to introduce MAIN_DOOR/INTERFACE to your application
our-db/our-app  <--INTERFACE--> others/public

Both tells how to implement such INTERFACE
This INTERFACE is also called as APPLICATION PROGRAMMING INTERFACE (API)

SOAP-API
REST-API
"""

"""
REST came after SOAP
- REST is popular
"""

"""
flask, fastapi, django frameworks are already implemented REST architecture

In all 3 framework, we just need to know how to create REST-API
"""

# ---------------
# create app
# ---------------
import flask
my_rest_api_app = flask.Flask("MyAppName")
#################################

# ---------------
# API-1 END POINT: URL http://127.0.0.1:5000/myrestapi1 mapped to route("/myrestapi1")
# ---------------
@my_rest_api_app.route("/myrestapi1")
def myrestapi1_function():
    import sqlite3
    conn = sqlite3.connect("mydb.sqlite3")
    c = conn.cursor()
    c.execute("select * from mytable")
    my_db_result = c.fetchall()
    return flask.jsonify(my_db_result)
#################################

# ---------------
# API-2 END POINT: URL http://127.0.0.1:5000/myrestapi2 mapped to route("/myrestapi2")
# ---------------
@my_rest_api_app.route("/myrestapi2")
def myrestapi2_function():
    import sqlite3
    conn = sqlite3.connect("mydb.sqlite3")
    c = conn.cursor()
    c.execute("select * from mypandastable")
    my_db_result = c.fetchall()
    return flask.jsonify(my_db_result)
#################################

# ---------------
# API-3 END POINT: URL http://127.0.0.1:5000/myrestapi3 mapped to route("/myrestapi3")
# ---------------
@my_rest_api_app.route("/myrestapi3")
def myrestapi3_function():
    import sqlite3
    conn = sqlite3.connect("mydb.sqlite3")
    c = conn.cursor()
    c.execute("select * from mytable")
    my_db_result_1 = c.fetchall()
    c.execute("select * from mypandastable")
    my_db_result_2 = c.fetchall()
    final_data = {"log_data": my_db_result_1, "pandas_data": my_db_result_2}
    return flask.jsonify(final_data)
#################################

# ---------------
# Run builtin webserver
# ---------------
my_rest_api_app.run() # host=127.0.0.1 default port=5000
#################################