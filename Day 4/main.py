barcode_colors = ['r', 'o', 'y', 'g', 'b', 'v']

def compare_substrings(substring: str, string: str, substring_length: int) -> str:
    for i in range(int(len(string)/len(substring))):
        for (a, b) in zip(substring, string[i*substring_length:(i*substring_length)+substring_length]):
            if a == b or b == '?' or a == '?':
                continue
            else:
                return ''
    return substring

def gen_and_compare_substrings(substring: str, string: str, substring_length: int) -> list[str]:
    output = []
    if substring.find('?') != -1:
        for i in range(substring.count('?')):
            for color in barcode_colors:
                substring_mut = substring.replace('?', color, 1)
                result = compare_substrings(substring_mut, string, substring_length)
                if result != '':
                    substring = substring_mut
                    break
    else:
        result = compare_substrings(substring, string, substring_length)
    if result != '':
        output.append(result)
    return output

def find_shortest_substring(barcode: str) -> str:
    for sub_length in range(1, len(barcode)+1):
        substring = barcode[:sub_length]
        barcode_mut = barcode
        
        if len(barcode)%sub_length != 0:
            while len(barcode_mut)%sub_length != 0:
                barcode_mut += "?"
        results = gen_and_compare_substrings(substring, barcode_mut, sub_length)
        if results != []:
            return results[0]
    return ''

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
    if not problem_1:
        long_code = ''.join(barcodes)
    instructions = []
    cost = 0
    #print(find_shortest_substring(barcodes[2]))
    if problem_1:
        for barcode in barcodes:
            substring = find_shortest_substring(barcode)
            if debug:
                print(substring)
            if substring != '':
                instructions.append(substring)
        for instruction in instructions:
            cost += len(instruction)
    else:
        instruction = find_shortest_substring(long_code)
        cost = len(instruction)
    print(cost)

if __name__ == "__main__":
    #program(test=False, debug=False)
    program(problem_1=False)