import sqlite3
import os

# 1. የ AI መጋዘን ማስጀመር
def init_ai_database():
    conn = sqlite3.connect('ai_knowledge.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vulnerabilities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            error_type TEXT NOT NULL,
            description TEXT NOT NULL,
            solution TEXT NOT NULL
        )
    ''')
    sample_data = [
        ('Weak Password', 'Using simple passwords like 123456 or admin.', 'Use strong alphanumeric passwords with special characters.'),
        ('Outdated Software', 'Running old software versions that have known bugs.', 'Always update your tools and packages using apt update && apt upgrade.')
    ]
    cursor.execute("SELECT COUNT(*) FROM vulnerabilities")
    if cursor.fetchone()[0] == 0:
        cursor.executemany('INSERT INTO vulnerabilities (error_type, description, solution) VALUES (?, ?, ?)', sample_data)
        conn.commit()
    conn.close()

# 2. ዋናው የ AI መርማሪ ሞተር
def ai_code_reviewer(file_to_scan):
    print(f"\n[AI] 'ai_knowledge.db' በመጠቀም {file_to_scan}ን መመርመር ተጀምሯል...")
    
    if not os.path.exists(file_to_scan):
        print(f"[X] ስህተት: '{file_to_scan}' የሚል ፋይል አልተገኘም!")
        return

    with open(file_to_scan, 'r') as file:
        file_content = file.read().lower()

    conn = sqlite3.connect('ai_knowledge.db')
    cursor = conn.cursor()
    cursor.execute("SELECT error_type, description, solution FROM vulnerabilities")
    rows = cursor.fetchall()
    conn.close()

    findings = []

    # AIው ፋይሉን ከመጋዘኑ ህጎች ጋር እያነጻጸረ ይፈልጋል
    for error_type, description, solution in rows:
        # ለፓይተን ደካማ ይለፍ ቃል
        if error_type == 'Weak Password' and ('123456' in file_content or 'admin' in file_content):
            findings.append((error_type, description, solution))
        # ለፓይተን ደካማ API Key
        elif error_type == 'Hardcoded API Key' and ('api_key' in file_content or 'secret' in file_content):
            findings.append((error_type, description, solution))
        # ለሶሊዲቲ ስማርት ኮንትራት (Reentrancy) ክፍተት ፍለጋ
        elif error_type == 'Reentrancy Vulnerability' and ('.call{value:' in file_content and 'balances[' in file_content):
            findings.append((error_type, description, solution))

    # ሪፖርት ማመንጨት
    report_file = "AI_Security_Report.txt"
    with open(report_file, 'w') as report:
        report.write("=========================================\n")
        report.write("        AI SECURITY REVIEW REPORT        \n")
        report.write("=========================================\n\n")
        
        if findings:
            report.write(f"[!] ማሳሰቢያ: በ {file_to_scan} ውስጥ ክፍተቶች ተገኝተዋል!\n\n")
            for idx, (err, desc, sol) in enumerate(findings, 1):
                report.write(f"{idx}. የችግሩ አይነት: {err}\n")
                report.write(f"   መግለጫ: {desc}\n")
                report.write(f"   መፍትሄ: {sol}\n")
                report.write("-" * 40 + "\n")
            print(f"[+] ምርመራው አልቋል! ሙሉ ሪፖርቱ '{report_file}' ውስጥ ተቀምጧል::")
        else:
            report.write("[+] እጅግ በጣም ጥሩ! ምንም አይነት የታወቀ የደህንነት ክፍተት አልተገኘም።\n")
            print("[+] ምርመራው አልቋል! ምንም ክፍተት አልተገኘም።")

# 3. የተጠቃሚ ምርጫ ማውጫ (Menu)
def main_menu():
    init_ai_database()
    while True:
        print("\n" + "="*30)
        print("   KALAB AI SCANNER MENU   ")
        print("="*30)
        print("1. የፓይተን ፋይል መርምር (.py)")
        print("2. የሶሊዲቲ ፋይል መርምር (.sol)")
        print("3. ውጣ (Exit)")
        
        choice = input("\nምርጫዎን ያስገቡ (1-3): ")
        
        if choice == '1':
            file_name = input("ሊመረመር የሚገባውን የፓይተን ፋይል ስም ያስገቡ (ለምሳሌ vulnerable_code.py): ")
            ai_code_reviewer(file_name)
        elif choice == '2':
            file_name = input("ሊመረመር የሚገባውን የሶሊዲቲ ፋይል ስም ያስገቡ (ለምሳሌ contract.sol): ")
            ai_code_reviewer(file_name)
        elif choice == '3':
            print("[+] መሣሪያው ተዘግቷል። ደህና ሰንብቱ ቃልኣብ!")
            break
        else:
            print("[X] ስህተት: እባክዎ ከ 1 እስከ 3 ያለውን ቁጥር ብቻ ይምረጡ!")

if __name__ == "__main__":
    main_menu()
