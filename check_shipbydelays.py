from datetime import datetime, timedelta
from datetime import datetime, date
import mysql.connector

connection = None
 
def mails_database(email_domain):
    global connection
    print(f"database value:{email_domain}")
    global user_id
    global data_base
    if email_domain==1:
        user_id="u351619888_waterberry"
        data_base="u351619888_OMS_WB"
    elif email_domain==2:
        user_id="u351619888_blumaple"
        data_base="u351619888_OMS_BM"
    elif email_domain==3:
        user_id="u351619888_mailParser"
        data_base="u351619888_API_MailParser"
    elif email_domain==4:
        user_id="u351619888_avyona"
        data_base="u351619888_OMS_Avyona"
    elif email_domain==5:
        user_id="u351619888_zibe"
        data_base="u351619888_Zibe"
    connection = mysql.connector.connect(
        host="193.203.184.110",
        user=user_id,
        password="Daintree123#", 
        database=data_base
    )
    return connection


def get_lates(email_domain):
        
    global connection
    global cursor
    cursor = None
    mails_database(email_domain)
    print(f"this is connection:{connection}")

    connection = mails_database(email_domain)
    
    cursor = connection.cursor()
    today = date.today()
    converted = today.strftime("%Y-%m-%d")
    # print(converted, type(converted))
    cursor.execute("""
    SELECT Order_ID, ASIN, prime, expedite, ShipBy, orderstatus
    FROM DB_ORDERS
    WHERE prime > 0 and orderstatus = 'unshipped' and ShipBy = %s
    """, (converted,))

    data = cursor.fetchall()
    print(data)
    


for i in range(5):
    get_lates(i+1)