try:
    with open("students.txt", "w") as file:
        file.write("Ali\n")
        file.write("Sara\n")
        file.write("Reza\n")
        file.write("Maryam\n")

    with open("students.txt", "r") as file:
        lines = file.readlines()

    print("Tedad daneshjoo ha:", len(lines))
    print("Esm daneshjoo ha:")
    for line in lines:
        print(line.strip())

except FileNotFoundError:
    print("Khata: file peyda nashod")
except PermissionError:
    print("Khata: ejaze dastresi be file ra nadarid")
except OSError:
    print("Khata: moshkeli dar kar ba file pish amad")
