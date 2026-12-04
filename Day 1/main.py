def problem(test = False, debug = False, problem_1=True):
    if test:
        file = "Day 1/test.txt"
    else:
        file = "Day 1/input.txt"
    
    with open(file) as active_file:
        file_contents = active_file.read()
    active_file.close()
    
    container_ids = {}
    result = 1
    
    for str in file_contents.split("\n"):
        if container_ids.get(int(str)) == None:
            container_ids[int(str)] = 1
        else:
            container_ids[int(str)] += 1
    
    if debug:
        print(container_ids)
        
    #sorts by frequency of id
    sorted_ids = {k: v for k, v in sorted(container_ids.items(), key=lambda item: item[1], reverse=problem_1)}
    if debug:
        print(sorted_ids)
    
    for i in range(3):
        x = list(sorted_ids)
        result *= x[i]

    print(result)
    

if __name__ == "__main__":
    problem()
    problem(problem_1=False)
