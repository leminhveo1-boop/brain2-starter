import os
import re

def rename_content(content):
    c = re.sub(r'thongphan23', 'ledinhtruyen', content, flags=re.IGNORECASE)
    c = re.sub(r'Thông Phan', 'Truyền LD', c, flags=re.IGNORECASE)
    c = re.sub(r'Thong Phan', 'Truyen LD', c, flags=re.IGNORECASE)
    c = re.sub(r'thong-phan', 'truyen-ld', c, flags=re.IGNORECASE)
    c = re.sub(r'thongphan', 'TruyenLD', c, flags=re.IGNORECASE)
    return c

def process_directory(base_dir):
    # Rename files and dirs first (bottom-up to avoid path corruption)
    for root, dirs, files in os.walk(base_dir, topdown=False):
        if '.git' in root or '.obsidian' in root or '.agent' in root:
            continue
            
        for name in files:
            new_name = rename_content(name)
            if new_name != name:
                os.rename(os.path.join(root, name), os.path.join(root, new_name))
                
        for name in dirs:
            new_name = rename_content(name)
            if new_name != name:
                os.rename(os.path.join(root, name), os.path.join(root, new_name))

    # Then replace content
    for root, dirs, files in os.walk(base_dir):
        if '.git' in root or '.obsidian' in root or '.agent' in root:
            continue
            
        for file in files:
            if file.endswith(('.md', '.yaml', '.ps1', '.html', '.txt', '.canvas', 'CNAME')):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    new_content = rename_content(content)
                    
                    if content != new_content:
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                except Exception as e:
                    print(f"Failed to process {filepath}: {e}")

process_directory('f:\\Antigravity\\brain2')
print("Replacement completed.")
