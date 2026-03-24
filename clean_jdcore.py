import os
import re

def clean_java_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove inline line number comments like /* 12 */ or /*    */
    content = re.sub(r'/\*\s*\d*\s*\*/\s?', '', content)
    
    # Remove the Location block at the end
    content = re.sub(r'/\*\s*Location:[\s\S]*?JD-Core Version:\s*[\d\.]+\s*\*/\s*', '', content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    base_dir = r"c:\Users\91902\Downloads\atm-simulation-system-main\src\main\java"
    count = 0
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.endswith('.java'):
                filepath = os.path.join(root, file)
                clean_java_file(filepath)
                count += 1
    print(f"Cleaned {count} Java files.")

if __name__ == '__main__':
    main()
