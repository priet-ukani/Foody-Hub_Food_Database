import pymysql
import pymysql.cursors
from pymysql.constants import CLIENT

# global variable for connecting to MySQL database, asked from user
db_meta : dict[str, str] = {}

def get_meta() -> None:
  db_meta["dbname"] = input("Please enter the name of the database that you have installed from 'food_database.sql': ").strip()
  db_meta["user"] = input("Please enter the username for your installed SQL RDBMS: ").strip()
  db_meta["pass"] = input("Please enter the password for your installed SQL RDBMS: ").strip()
  print("--------------------")

def connectAndSendQuery(query: str):
    # Connect to the database.
    connection = pymysql.connect(host='localhost',
                                 port=3306,
                                 user=db_meta["user"],
                                 password=db_meta["pass"],
                                 db=db_meta["dbname"],
                                 cursorclass=pymysql.cursors.DictCursor,
                                 client_flag=CLIENT.MULTI_STATEMENTS)

    if connection.open is False:
        print("Connection refused! Either username, or the password is incorrect, or the user doesn't have sufficient privileges to access the database.")
        return Exception, []

    try:
        cur = connection.cursor()
        cur.execute(query)
        ans_tup = cur.fetchall()
        connection.commit()
        ans_lst = list(ans_tup)

        return 0, ans_lst

    except Exception as e:
        if connection.open is True:
            connection.rollback()
        print(e)
        return Exception, []
