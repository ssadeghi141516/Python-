class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.readers = []

    def add_reader(self, name):
        if name not in self.readers:
            self.readers.append(name)
        else:
            print(name, "ghablan dar list vojod darad")

    def get_info(self):
        info = {
            "title": self.title,
            "author": self.author,
            "readers_count": len(self.readers)
        }
        return info

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, Readers: {len(self.readers)}"

    def __lt__(self, other):
        return self.pages < other.pages


book1 = Book("Boof Koor", "Sadegh Hedayat", 120)
book2 = Book("Kelidar", "Mahmoud Dolatabadi", 2800)

book1.add_reader("Ali")
book1.add_reader("Sara")
book1.add_reader("Ali")

book2.add_reader("Reza")

print(book1)
print(book2)

if book1 < book2:
    print(book1.title, "safahat kamtari darad")
elif book2 < book1:
    print(book2.title, "safahat kamtari darad")
else:
    print("tedad safahat har do barabar ast")
