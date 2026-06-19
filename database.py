import sqlite3 as sql

database_name = 'budget_db.db'


def initialize():


    with sql.connect(database_name) as conn:

        cursor = conn.cursor()

        expenses_table = '''

        CREATE TABLE IF NOT EXISTS Expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date DATE NOT NULL,
            expense REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL
        );

        '''

        cursor.execute(expenses_table)

        conn.commit()

def add_entry(d, e, c, de):

    data = (d, e, c, de)

    with sql.connect(database_name) as conn:

        cursor = conn.cursor()

        expense_insert = '''

            INSERT INTO Expenses (date, expense, category, description)
            VALUES (?, ?, ?, ?);

        '''
        cursor.execute(expense_insert, data)
        conn.commit()

def fetch_entries():

    with sql.connect(database_name) as conn:

        cursor = conn.cursor()

        fetching_query = '''

        SELECT * FROM Expenses

        -- WHERE strftime("%Y", date) = strftime("%Y", "now")
        
        -- ORDER BY strftime("%m", date) ASC;

        ORDER BY date ASC

        '''

        cursor.execute(fetching_query)
        
        return cursor.fetchall()
    
def fetch_entries_current_month():
    pass

def fetch_prices():

    with sql.connect(database_name) as conn:

        cursor = conn.cursor()

        fetching_query = '''
        SELECT SUM(expense), category FROM Expenses

        GROUP BY category

        ORDER BY SUM(expense) ASC
        '''
        cursor.execute(fetching_query)

        return cursor.fetchall()
    
def fetch_prices_current_month():

    with sql.connect(database_name) as conn:

        cursor = conn.cursor()

        fetching_query = '''

        SELECT SUM(expense), category FROM Expenses

        WHERE strftime('%Y', date) = strftime('%Y', 'now')
        AND strftime('%m', date) = strftime('%m', 'now')
        GROUP BY category
        ORDER BY SUM(expense) ASC

        '''

        cursor.execute(fetching_query)
        
        return cursor.fetchall()