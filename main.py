import os

ANSWER = '把那本塵封三年的報稅手冊翻到第一頁'

def validate_single_line(text: str) -> str:
    if not isinstance(text, str) or not text.strip():
        raise ValueError('Answer must be non-empty text.')
    if '\n' in text or '\r' in text:
        raise ValueError('Answer must be a single line.')
    if not (1 <= len(text) <= 199):
        raise ValueError('Answer length must be between 1 and 199 characters.')
    return text

def write_entry(path: str = '/output/entry.txt') -> str:
    validated = validate_single_line(ANSWER)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(validated)
    return path

if __name__ == '__main__':
    write_entry()
