diskette = 1.44 * 1024 * 1024;

pages = 100
lines = 50
symbols = 25
bytes_per_symbol = 4

book_size = pages * lines * symbols * bytes_per_symbol

books = int(diskette // book_size)

print("Количество книг, помещающихся на дискету:", books)
