def program(test = False, debug = False, problem_1 = True):
    if test:
        file = "test.txt"
    else:
        file = "input.txt"

    with open(file) as active_file:
        file_contents = active_file.read()
    active_file.close()
    
    

if __name__ == "__main__":
    program(test=True, debug=True)