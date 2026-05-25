import sqlite3

def add_new_rule(error_type, description, solution):
    conn = sqlite3.connect('ai_knowledge.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO vulnerabilities (error_type, description, solution)
        VALUES (?, ?, ?)
    ''', (error_type, description, solution))
    conn.commit()
    conn.close()
    print(f"[+] አዲስ እውቀት በተሳካ ሁኔታ ተጨምሯል: {error_type}")

if __name__ == "__main__":
    # የሶሊዲቲ ስማርት ኮንትራት ክፍተት ማስተማር
    add_new_rule(
        'Reentrancy Vulnerability', 
        'External call before updating contract balance state variable.', 
        'Use the Checks-Effects-Interactions pattern or ReentrancyGuard nonReentrant modifier.'
    )
