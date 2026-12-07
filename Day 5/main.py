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
    button_combos = []
    new_button_combos = []
    last_button_combos= []
    last_result = 0
    latest_results = []
    valid_combos: dict[int, str] = {}

    for button_amount in range(max_button_amount+1):
        result = starting_number
        if button_amount == 0:
            button_combos.append('')
            last_button_combos.append('')
            valid_combos[starting_number] = ''
            continue

        for button_combo in last_button_combos:
            result = calculate_buttons(button_combo, starting_number)
            latest_results.append(result)

            if result == 0:
                selected_buttons = [item for item in possible_buttons if re.match(r'\[\d\]|\[0->\d\]', item) != None]
                new_button_combos += [button_combo+item for item in selected_buttons if calculate_buttons(button_combo+item) != starting_number or calculate_buttons(button_combo+item) not in valid_combos]
            else:
                selected_buttons = [item for item in possible_buttons if re.match(fr'\[[^{result}]->\d]', item) == None]
                new_button_combos += [button_combo+item for item in selected_buttons if calculate_buttons(button_combo+item) != starting_number or calculate_buttons(button_combo+item) not in valid_combos]
            
            for new_combo in new_button_combos:
                valid_combos[calculate_buttons(new_combo)] = new_combo
        
        button_combos += new_button_combos
        last_button_combos.clear()
        last_button_combos += new_button_combos
        new_button_combos.clear()    
    
    return valid_combos

def calculate_buttons(buttons_pressed: str, starting_number = 0) -> int:
    result = starting_number
    buttons_pressed_list = separate_buttons(buttons_pressed)
    for button in buttons_pressed_list:
        result = calculate_button_result(button, result)
    
    return result

def program(test = False, debug = False, problem_1 = True):
    if debug:
        print(f"173: {to_octal(123)}")
        print(f"2, 2.5: {floored_division(5, 2)}, {5/2}")
        print(f"10: {multiplication(5, 2)}")
        print(f"53, 0: {backspace(532)}, {backspace(0)}")
        print(f"808: {replace(101, 1, 8)}")
        print(f"42, 2: {append(4, 2)}, {append(0, 2)}\n")
    
    if test:
        file = "test.txt"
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
    
    if not test:
        possible_buttons = file_contents.split()
        if debug:
            print(possible_buttons)
        
        if problem_1:
            button_limit = 3
        else:
            button_limit = 6
        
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
    program(debug=True, problem_1=False)