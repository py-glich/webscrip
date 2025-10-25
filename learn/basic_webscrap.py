from bs4 import BeautifulSoup  # Import BeautifulSoup for parsing HTML

# Step 1: Open and read the saved HTML file
with open("sample.html", "r", encoding="utf-8") as f:
    html_doc = f.read()  # Read the full content of the HTML file

# Step 2: Parse the HTML using BeautifulSoup
soup = BeautifulSoup(html_doc, 'html.parser')  # Create a BeautifulSoup object

# Step 3: Print the formatted HTML structure (nicely indented)
print(soup.prettify())  # Shows the entire HTML in a readable format
print("---------")

# Step 4: Access and print the <title> tag
print(soup.title)  # Prints the full <title> tag and its content
print("---------")

# Step 5: Print only the text (string) inside the <title> tag
print(soup.title.string)  # Prints just the title text (e.g., "The Dormouse's story")
print("---------")

# Step 6: Find and print the parent tag of the <title> tag
print(soup.title.parent.name)  # Prints the parent tag name (e.g., "head")
print("---------")

# Step 7: Access and print the first <p> tag in the document
print(soup.p)  # Prints the first paragraph tag and its contents
print("---------")

# Step 8: Find all <div> tags (if any) and print them
print(soup.find_all('div'))  # Returns a list of all <div> tags in the HTML
print("---------")

# Step 9: Access and print the first <a> (anchor/link) tag
print(soup.a)  # Prints the first <a> tag found
print("---------")

# Step 10: Find and print all <a> tags (links) in the document
print(soup.find_all('a'))  # Returns a list of all <a> tags
print("---------")

# Step 11: Find the element with id="link3" and print it
print(soup.find(id="link3"))  # Finds the specific tag with the given id
print("---------")

# Step 12: Loop through all <a> tags and print their 'href' attribute values (the link URLs)
for link in soup.find_all('a'):
    print(link.get('href'))  # Extracts and prints the href of each <a> tag
    print(link.get_text())
print("---------")

# Step 13: Print all text from the HTML document (without tags)
print(soup.get_text())  # Extracts and prints all text from the HTML (ignores tags)
