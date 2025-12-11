import mysql.connector
import bcrypt


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1515",
    database="secure_users_db"
)
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255) UNIQUE,
        password_hash VARCHAR(255)
    )
""")
conn.commit()


def register_user(username, password):
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    try:
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (%s, %s)", (username, hashed))
        conn.commit()
        print(" User registered securely.")
        print(hashed)
    except mysql.connector.IntegrityError:
        print(" Username already exists!")

def login_user(username, password):
    cursor.execute("SELECT password_hash FROM users WHERE username=%s", (username,))
    record = cursor.fetchone()
    
    
    if record:
        stored_hash = record[0]
        if isinstance(stored_hash, str):
            stored_hash = stored_hash.encode('utf-8')
            
        if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
            print("Login successful! \nAccess granted.")
        else:
             print("Invalid username or password.")
    else:
        print("Invalid username or password.")


print("=== Secure Login System ===")
choice = input("Do you want to Register or Login? \nR=Register     L=Login: ").lower()

if choice == 'r':
    u = input("Enter username: ")
    p = input("Enter password: ")
    register_user(u, p)
elif choice == 'l':
    u = input("Enter username: ")
    p = input("Enter password: ")
    login_user(u, p)

conn.close()



conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1515",
    database="secure_users_db"
)


cursor = conn.cursor(dictionary=True)

cursor.execute("SELECT * FROM users;")
for row in cursor.fetchall():
    
    print(row["id"], row["username"], row["password_hash"])


cursor.execute("SHOW TABLES;")
print("Tables:", [r['Tables_in_secure_users_db'] for r in cursor.fetchall()]) 

cursor.execute("DESCRIBE users;")
for col in cursor.fetchall():
    print(col)
