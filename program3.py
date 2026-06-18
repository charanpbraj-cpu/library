books = {
    101: "Python Programming",
    102: "Data Structures",
    103: "Database Management",
    104: "Computer Networks",
    105: "Operating Systems"
}

book_id = int(input("Enter Book ID: "))

if book_id in books:
    print("Book Name:", books[book_id])
else:
    print("Book ID not found")