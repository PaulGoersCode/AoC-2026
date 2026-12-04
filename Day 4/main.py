def find_shortest_substring(barcode: str) -> str:
    for sub_length in range(1, len(barcode)):
        substring = barcode[:sub_length]
        barcode_mut = barcode
        
        if len(barcode)%sub_length != 0:
            while len(barcode_mut)%sub_length != 0:
                barcode_mut += "?"
        for i in range(len(barcode_mut)):
            if all(a == b or b == '?' for (a, b) in zip(substring, barcode_mut[i*sub_length:i+sub_length*sub_length])):
                return substring

    return barcode

def program(test = False, debug = False, problem_1 = True):
    if test:
        file = "test.txt"
    else:
        file = "input.txt"

    with open(file) as active_file:
        file_contents = active_file.read()
    active_file.close()
    
    if debug:
        print(16%1)
        print("hiho"[:2],"hi" == "hiho"[:2])
    
    barcodes = file_contents.split()
    for barcode in barcodes:
        print(find_shortest_substring(barcode))

if __name__ == "__main__":
    program(test=True, debug=True)