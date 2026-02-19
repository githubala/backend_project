import sqlite3
import os

db_path = 'instance/database.db'

if not os.path.exists(db_path):
    print(f"Database file not found at {db_path}")
    exit(1)

# Connect to the database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

if not tables:
    print("Database is empty - no tables found")
    conn.close()
    exit(0)

print("=" * 80)
print("DATABASE CONTENTS")
print("=" * 80)

for table in tables:
    table_name = table[0]
    print(f"\n{'=' * 80}")
    print(f"TABLE: {table_name}")
    print(f"{'=' * 80}")
    
    cursor.execute(f"SELECT * FROM {table_name};")
    rows = cursor.fetchall()
    
    # Get column names
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = [col[1] for col in cursor.fetchall()]
    
    if not rows:
        print(f"  (empty table)")
    else:
        # Print header
        print(f"  {' | '.join(columns)}")
        print(f"  {'-' * (len(' | '.join(columns)))}")
        
        # Print rows
        for row in rows:
            print(f"  {' | '.join(str(val) for val in row)}")
    
    print(f"\n  Total rows: {len(rows)}")

conn.close()
print(f"\n{'=' * 80}")
