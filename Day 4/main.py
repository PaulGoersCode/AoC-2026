barcode_colors = ['r', 'o', 'y', 'g', 'b', 'v']

def compare_substrings(substring: str, string: str, substring_length: int) -> str:
    for i in range(len(string)):
            if all(a == b or b == '?' for (a, b) in zip(substring, string[i*substring_length:i+substring_length*substring_length])):
                return substring
            else:
                return ''

def gen_and_compare_substrings(substring: str, string: str, substring_length: int) -> list[str]:
    output = []
    for i in len(substring):
        if substring[i] == '?':
            for color in barcode_colors:
                substring_mut = substring[i] = color
                result = compare_substrings(substring_mut, string, substring_length)
                if result != '':
                    output.append(result)
        else:
            result = compare_substrings(substring, string, substring_length)
            if result != '':
                output.append(result)

def find_shortest_substring(barcode: str) -> str:
    for sub_length in range(1, len(barcode)):
        substring = barcode[:sub_length]
        barcode_mut = barcode
        
        if len(barcode)%sub_length != 0:
            while len(barcode_mut)%sub_length != 0:
                barcode_mut += "?"
            gen_and_compare_substrings(substring, barcode_mut, sub_length)
        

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