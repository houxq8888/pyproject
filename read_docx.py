import docx

def read_docx(file_path):
    doc = docx.Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

# 调用函数读取文档
file_path = 'd:\virtualMachine\github\pyproject\temp.zip'
content = read_docx(file_path)
print(content)