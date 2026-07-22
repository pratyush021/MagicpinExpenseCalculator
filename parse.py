from pypdf import PdfReader 

indx = 0

list = []
with open("res.txt", "w", encoding="utf-8") as f: 
    from pypdf import PdfReader

    # Load your PDF file
    reader = PdfReader("statement.pdf")

    # Loop through pages and extract text
    for index, page in enumerate(reader.pages):
        indx = indx + 1; 
        text = page.extract_text()
        list.append(text) 
        #if '₹' in text: 
        #    print(text)

        f.write(f"--- Page {index + 1} ---\n")
        f.write(text + "\n\n")
    
print("Text saved to res.txt"); 
print(f"total saved indexes: {len(list)}")

print("sample text extracted below") 

print(list[-1])


print("==============================") 

print(list[4])
