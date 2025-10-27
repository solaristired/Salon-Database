import sqlite3
from sqlite3 import Error
from datetime import datetime

def main_menu():
    print("Welcome to the LB hair salon database!")
    print("-------------")
    print("Type out the following letters to access into the database")
    print("1.MA(To make a appointment)")
    print("2.V(View appointments)")
    print("3.C(Cancel a appointment)")
    print("4.E(Edit your profile)")
    print("5.Q(Quit the database)")
    print("-------------")
    
    x = input("Chose the following by typing the corresponding letters: ").strip().upper()
    return x
    

def appointment_created(conn, user_name):
    
    username_id = input("Enter your username: ")
    if if_appointment_already_exists(conn, username_id):
        print("You already created a appointment. If you need to cancel, go through the options")
        return
    
    while True:
        month_and_text_id = input("Enter the date(MM/DD/YYYY): ")
        try:
            month, day, year = map(int,month_and_text_id.split("/")) 
            if year >= 2025:
                break
            else:
                print("Year must be 2025 or later.")
        except:
            print("Invalid format. Please enter the date as MM/DD/YYYY.")
    
    
    
    time_slot = input("Enter a time: ")
    services_for_hair = input("Enter the hair services you want: ")
    stylist_id = input("Enter the worker id: ")
    
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO appointment(username_id,month_and_text_id, time_slot, services_for_hair, stylist_id) VALUES (?, ?, ?, ?, ?)",
        (username_id,month_and_text_id, time_slot, services_for_hair, stylist_id)
    )
    conn.commit()
    print("Appointment has been saved")

def view_appointment(conn, user_name):
    cur = conn.cursor()
    cur.execute("SELECT * FROM appointment")
    rows = cur.fetchall()
    if rows:
        for row in rows:
            print(row)
    else:
        print("No Appointments have been found")
        

def if_appointment_already_exists(conn, username_id):
   sql = "SELECT COUNT(*) FROM appointment WHERE username_id = ?"
   cur = conn.cursor()
   cur.execute(sql,(username_id,))
   return cur.fetchone()[0] > 0
    
    
    

def if_username_already_exists(conn, user_name):
    sql = "SELECT COUNT(*) FROM users WHERE user_name = ?"
    cur = conn.cursor()
    cur.execute(sql, (user_name,))
    return cur.fetchone()[0] > 0

def cancel_appointment(conn):
    username_id = input("Enter your username to cancel your appointment: ").strip()
    if not if_appointment_already_exists(conn, username_id):
        print("No appointment exists.")
        return
    
    acceptance = input("Do you want to cancel your appointment? (Y/N): ").strip().upper()
    
    if acceptance == "Y":
        cur = conn.cursor()
        cur.execute("DELETE FROM appointment WHERE username_id = ?", (username_id,))
        conn.commit()
        print("Appointment cancelled successfully.")
    else:
        print("Cancellation cancel. Try again later")
        
    





try:
    
    # Connecting to database
    conn = sqlite3.connect('LB_Salon.db')
    cur = conn.cursor()
    # Gets user input
    user_name = input("Enter username: ").strip()

    # If username exists, message will pop. If it doesn't exist, new user will appear
    if not if_username_already_exists(conn, user_name):
        cur.execute("INSERT INTO users (user_name) VALUES (?)", (user_name,))
        conn.commit()
        print("Welcome new user!")

   
    #cur.execute('SELECT * FROM users')
    #rows = cur.fetchall()
    #for row in rows:
        #print(row)

     
    x = main_menu()
    if x == "MA":
        print("You are creating a new appointment.")
        print("Welcome! To help you guide with creating a new appointment, we offer 3 services at the Hair Salon.")
        print("For these services, we offer haircuts, styling and coloring. Our four talented workers(Miranda, Jason, Kira and Zeke) have years of experience to provide the best services for you")
        print("To setup a appointment with one of the stylist, enter the following below.")
        appointment_created(conn, user_name)
    
    elif x == "V":
        print("You selected to view appointments")
        view_appointment(conn,user_name)
        
    elif x == "C":
        print("You selected to cancel your appointment")
        print("If something popped up where you can't reach your appointment, press z to cancel your appointment.")
        cancel_appointment(conn)
        
        
    elif x == "E": #for this part, I need to sort out manny code or share out my code for this information.
        print("Welcome to editing your profile. In this section, you can edit your profile picture or account information.")
        
    
    elif x == "Q": #exit out the database.
        print("quitting the database")
        exit()
        
    else:
        print("Wrong commands. Try again")
    
    
    
    

except Error as e: # if the database doesn't connect lol
    print("Database failed to connect")
    print("Failed:", e)

finally:
    if conn:
        conn.close()
