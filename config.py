import oracledb
def get_connection():
 return oracledb.connect(
 user="c##scott",
 password="tiger",
 dsn="localhost:1521/XE"
 )
