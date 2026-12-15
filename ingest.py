import duckdb

# Synthetic change events, including an update and a deletion.
events = [(1, 101, 20.0, 1, False), (2, 102, 35.0, 1, False),
          (1, 101, 25.0, 2, False), (3, 101, 10.0, 1, False),
          (3, 101, 10.0, 2, True)]
with duckdb.connect('retail.duckdb') as con:
    con.execute('CREATE SCHEMA IF NOT EXISTS bronze')
    con.execute('''CREATE TABLE IF NOT EXISTS bronze.order_events (
        order_id INTEGER, customer_id INTEGER, amount DECIMAL(12,2),
        version INTEGER, is_deleted BOOLEAN, PRIMARY KEY(order_id, version))''')
    con.executemany('INSERT INTO bronze.order_events VALUES (?, ?, ?, ?, ?) ON CONFLICT DO NOTHING', events)
