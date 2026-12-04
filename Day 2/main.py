waypoint_nums = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

waypoint_distances_from_r = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def parse_path(path: str) -> list[str]:
    path_list = []
    
    for c in path:
        path_list.append(c)
    
    return path_list

def get_distance_to_waypoint(current_pos: str, waypoint: str) -> int:
    distance = 0
    pos = 0
    
    current_pos_num = waypoint_nums[current_pos]
    waypoint_num = waypoint_nums[waypoint]
    
    pos = current_pos_num
    
    old_pos = pos
    pos += 1
    mod_pos = pos % len(waypoint_nums)
    while mod_pos != waypoint_num:
        pos += 1
        mod_pos = pos % len(waypoint_nums)
    
    distance = pos - old_pos
    return distance

def get_distance_of_travel(path_command: str, starting_waypoint = "r", debug = False) -> int:
    distance = 0
    current_waypoint = starting_waypoint
    
    parsed_path = parse_path(path_command)
    
    old_distance = distance
    distance += get_distance_to_waypoint(starting_waypoint, parsed_path[0])
    if debug:
        print(f"moved {distance-old_distance} from {starting_waypoint} to {parsed_path[0]} (total:{distance})")
    
    for i in range(len(parsed_path)-1):
        old_distance = distance
        distance += get_distance_to_waypoint(parsed_path[i], parsed_path[i+1])
        current_waypoint = parsed_path[i+1]
        if debug:
            print(f"moved {distance-old_distance} from {parsed_path[i]} to {parsed_path[i+1]} (total:{distance})")
    
    #for k, v in waypoint_nums.items():
    #    if v == pos:
    #        current_waypoint = k
    
    return distance

def program(test = False, debug = False, problem_1 = True):
    if debug:
        print(f"Testing 'get distance' function:\n\tDistance from 'r' to 'y' (should be 2): {get_distance_to_waypoint("r", "y")}\n\tDistance from 'r' to 'r' (should be 6): {get_distance_to_waypoint("r", "r")}\n\tDistance from 'b' to 'v' (should be 1): {get_distance_to_waypoint("b", "v")}")
        print(f"Testing parse_path\n\tParse 'roygbv': {parse_path("roygbv")}")
    
    if test:
        file = "Day 2/test.txt"
    else:
        file = "Day 2/input.txt"
    
    with open(file) as active_file:
        file_contents = active_file.read()
    active_file.close()
    
    if problem_1:
        print(get_distance_of_travel(file_contents, debug=debug))
    else:
        contents_list = parse_path(file_contents)
        sorted_contents_list = sorted(contents_list, key=lambda item: waypoint_distances_from_r[item], reverse=True)
        if debug:
            print(sorted_contents_list)
        print(get_distance_of_travel(''.join(sorted_contents_list), debug=debug))

if __name__ == "__main__":
    #program(True, True)
    #program(True, True, False)
    program()
    program(problem_1=False)