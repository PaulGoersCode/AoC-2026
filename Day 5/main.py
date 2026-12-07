import math
import re

def append(input: int, addition: int) -> int:
    if input == 0:
        return addition
    stringified_output = str(input) + str(addition)
    return int(stringified_output)

def multiplication(number: int, multiplier: int) -> int:
    result = number * multiplier
    return result

def floored_division(dividend: int, divisor: int) -> int:
    quotient = dividend/divisor
    floored_quotient = math.floor(quotient)
    return floored_quotient

def replace(input: int, A: int, B: int) -> int:
    stringified_input = str(input)
    output = ''.join(item if item != str(A) else str(B) for item in stringified_input)
    return int(output)

def to_octal(number: int) -> int:
    octalized = oct(number)
    output = int(str(octalized)[2:])
    return output

def backspace(number: int) -> int:
    stringified_number = str(number)
    if len(stringified_number) == 1:
        return 0
    output = int(stringified_number[:-1])
    return output

def separate_buttons(buttons_str: str) -> list[str]:
    buttons = re.findall(r'\[[^\[\]]+\]', buttons_str)
    return buttons

def calculate_button_result(pressed_button: str, input_number = 0) -> int:
    result = input_number
    
    button_numbers = [int(char) for char in pressed_button if char.isnumeric()]
    button_type = ''.join('A' if char.isnumeric() else char for char in pressed_button)
    match button_type:
        case '[A]':
            result = append(result, button_numbers[0])
        case '[*A]':
            result = multiplication(result, button_numbers[0])
        case '[/A]':
            result = floored_division(result, button_numbers[0])
        case '[A->A]':
            result = replace(result, button_numbers[0], button_numbers[1])
        case '[oct]':
            result = to_octal(result)
        case '[bksp]':
            result = backspace(result)
    
    if result > 9999:
        return input_number
    else:
        return result


#TODO: Rewrite loop to instead make a list of button_combos to investigate. investigating a button_combo involves adding every available button to the end of the combo and seeing if it reaches a new number. If the new combo reaches a new number, add it to the list; if not, discard it.
def generate_button_combos(possible_buttons: list[str], max_button_amount: int, starting_number = 0) -> dict[int, str]:
    valid_combos: dict[int, str] = {}
    
    combos_to_investigate = ['']
    valid_combos[starting_number] = ''
    
    while len(combos_to_investigate) != 0:
        button_combo = combos_to_investigate.pop(0)
        result = calculate_buttons(button_combo)
        if result == 0:
            selected_buttons = [button for button in possible_buttons if re.match(r'\[\d\]|\[0->\d\]', button) != None]
            for button in selected_buttons:
                result = calculate_buttons(button_combo+button)
                if result not in valid_combos:
                    if max_button_amount == -1 or len(separate_buttons(button_combo+button)) <= max_button_amount:
                        valid_combos[result] = button_combo+button
                        combos_to_investigate.append(button_combo+button)
                    else:
                        continue
                else:
                    continue
        else:
            selected_buttons = [button for button in possible_buttons if re.match(fr'\[[^{result}]->\d]', button) == None]
            for button in selected_buttons:
                result = calculate_buttons(button_combo+button)
                if result not in valid_combos:
                    if max_button_amount == -1 or len(separate_buttons(button_combo+button)) <= max_button_amount:
                        valid_combos[result] = button_combo+button
                        combos_to_investigate.append(button_combo+button)
                    else:
                        continue
                else:
                    continue
    
    return valid_combos

def calculate_buttons(buttons_pressed: str, starting_number = 0) -> int:
    result = starting_number
    buttons_pressed_list = separate_buttons(buttons_pressed)
    for button in buttons_pressed_list:
        result = calculate_button_result(button, result)
    
    return result

def program(test = False, test2 = False, debug = False, problem_1 = True):
    if debug:
        print(f"173: {to_octal(123)}")
        print(f"2, 2.5: {floored_division(5, 2)}, {5/2}")
        print(f"10: {multiplication(5, 2)}")
        print(f"53, 0: {backspace(532)}, {backspace(0)}")
        print(f"808: {replace(101, 1, 8)}")
        print(f"42, 2: {append(4, 2)}, {append(0, 2)}\n")
    
    if test:
        file = "test.txt"
    elif test2:
        file = "test2.txt"
    else:
        file = "input.txt"
    
    with open(file) as active_file:
        file_contents = active_file.read()
    active_file.close()
    
    if test:
        test_buttons = file_contents.split("\n")
        #if debug:
        #    for buttons in test_buttons:
        #        print(f"{buttons}: {calculate_button_result(separate_buttons(buttons, 3))}")
    
    if test2:
        possible_buttons = file_contents.split()
        if debug:
            print(possible_buttons)
        
        if problem_1:
            button_limit = 3
        else:
            button_limit = -1
        
        generated_combos = generate_button_combos(possible_buttons, button_limit)
        #if debug:
        #    print(generated_combos)
        
        generated_combos = {k: v for k, v in sorted(generated_combos.items())}
        if debug:
            print(generated_combos)
        
        summed_button_numbers = 0
        for key in generated_combos:
            summed_button_numbers += key

        print(summed_button_numbers)
    
    if not test and not test2:
        possible_buttons = file_contents.split()
        if debug:
            print(possible_buttons)
        
        if problem_1:
            button_limit = 3
        else:
            button_limit = -1
        
        generated_combos = generate_button_combos(possible_buttons, button_limit)
        #if debug:
        #    print(generated_combos)
        
        generated_combos = {k: v for k, v in sorted(generated_combos.items())}
        if debug:
            print(generated_combos)
        
        summed_button_numbers = 0
        for key in generated_combos:
            summed_button_numbers += key

        print(summed_button_numbers)

if __name__ == "__main__":
    program(problem_1=False)