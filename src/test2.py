big_list = [
    ["apple", "banana"],
    ["cherry", "date", "elderberry"],
    ["fig", "grape"]
]

target = "date"

def coordsCell(cell):
        for r, row in enumerate(big_list):
            if cell in row:
                c = row.index(cell)
                return [r, c]
            
print(coordsCell(target))