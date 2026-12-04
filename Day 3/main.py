#square sizes
#
# size is distance to next vertex
#
# size 1:
#   ##
#   ##
#
# size 2:
#   #.#
#   . .
#   #.#
#
# size 3:
#   #..#
#   .  .
#   .  .
#   #..#
#
# etc.

def make_map_list(map: str) -> list[str]:
    map_list = map.split("\n")
    return map_list

def get_map_size(map: str) -> tuple[int, int]:
    map_rows = make_map_list(map)
    
    size_x = len(map_rows[0])
    size_y = len(map_rows)
    
    output = size_x, size_y
    return output

def n_size_squares(n: int, map_list: list[str]) -> int:
    squares = 0
    lowest_row = len(map_list) - (n + 1)
    
    for i in range(lowest_row+1):
        furthest_column = len(map_list[i]) - (n + 1)
        for x in range(furthest_column+1):
            current_row = map_list[i]
            next_row = map_list[i+n]
            if current_row.find('#', x,x+1) == -1:
                continue
            if current_row.find('#', x+n,x+n+1) == -1:
                continue
            if next_row.find('#', x,x+1) == -1:
                continue
            if next_row.find('#', x+n,x+n+1) == -1:
                continue
            squares += 1
    
    return squares

def find_squares(map: str) -> int:
    output = 0
    map_size = get_map_size(map)
    map_list = make_map_list(map)
    max_square_size = min(map_size[0], map_size[1])
    
    for i in range(1, max_square_size):
        output += n_size_squares(i, map_list)
    
    return output

def n_size_rotated_squares(n: int, map_list: list[str]) -> int:
    squares = 0
    
    lowest_row = len(map_list) - (n + 1)
    for row in range(lowest_row+1):
        furthest_column = len(map_list[row]) - (n + 1)
        for col in range(furthest_column+1):
            for rot_offset in range(1, n):
                top_row = map_list[row]
                next_top_row = map_list[row+rot_offset]
                next_bottom_row = map_list[row+n-rot_offset]
                bottom_row = map_list[row+n]
                if top_row.find('#', col+rot_offset, col+rot_offset+1) == -1:
                    continue
                if next_top_row.find('#', col+n, col+n+1) == -1:
                    continue
                if next_bottom_row.find('#', col, col+1) == -1:
                    continue
                if bottom_row.find('#', col+n-rot_offset, col+n+1-rot_offset) == -1:
                    continue
                squares += 1
    
    return squares

def find_rotated_squares(map: str) -> int:
    output = 0
    map_size = get_map_size(map)
    map_list = make_map_list(map)
    max_square_size = min(map_size[0], map_size[1])
    
    for i in range(1, max_square_size):
        if i == 1:
            continue
        output += n_size_rotated_squares(i, map_list)
    
    return output

def program(test=False, debug=False, problem_1=True):
    if test:
        file = "Day 3/test.txt"
    else:
        file = "Day 3/input.txt"
    
    with open(file) as active_file:
        file_contents = active_file.read()
    active_file.close()
    
    if debug:
        print(get_map_size(file_contents))
    
    total_squares = find_squares(file_contents)
    if not problem_1:
        total_squares += find_rotated_squares(file_contents)
    
    print(total_squares)

if __name__ == "__main__":
    program(test=False, problem_1=False)
    #program()