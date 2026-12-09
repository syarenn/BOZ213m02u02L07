# m02u02L07 (Sudoku)

# Listenin 1'den 9'a kadar tüm rakamları
# içerip içermediğini kontrol eden fonksiyon.
def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]


# Sudoku'yu temsil eden satırların listesi.
rows = []

for r in range(9):
    rows.append(input("Satır #" + str(r + 1) + ": "))

ok = True

# Tüm satırların doğruluğunu kontrol et.
for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break

# Tüm sütunların doğruluğunu kontrol et.
if ok:
    for c in range(9):
        column = []

        for r in range(9):
            column.append(rows[r][c])

        if not checkset(column):
            ok = False
            break

# Tüm alt karelerin (3x3) doğruluğunu kontrol et.
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            square = []

            for i in range(3):
                for j in range(3):
                    square.append(rows[r + i][c + j])

            if not checkset(square):
                ok = False

# Sonucu ekrana yazdır.
if ok:
    print("Evet")
else:
    print("Hayır")
