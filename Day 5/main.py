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

def separate_buttons(buttons_str: str, max_button_amount: int) -> list[str]:
    buttons = []
    button_end = 0
    while len(buttons) < max_button_amount:
        button_start = buttons_str.find("[", button_end)
        if button_start == -1:
            break
        button_end = buttons_str.find("]", button_start)
        buttons.append(buttons_str[button_start:button_end+1])
    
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
    
    return result

def generate_button_combos(possible_buttons: list[str], max_button_amount: int, starting_number = 0) -> list[str]:
    button_combos = []
    new_button_combos = []
    last_button_combos= []

    for button_amount in range(max_button_amount+1):
        result = starting_number
        if button_amount == 0:
            button_combos.append('')
            last_button_combos.append('')
            continue

        for button in last_button_combos:
            result = calculate_button_result(button, result)
            if result == 0:
                selected_buttons = [item for item in possible_buttons if re.match(r'\[\d\]|\[0->\d\]|\[[^\d]{1,}\]', item) != None]
                new_button_combos.append(button for button in selected_buttons)
            else:
                selected_buttons = [item for item in possible_buttons if re.match(fr'\[{result}->\d\]', item) == None]
                new_button_combos.append(button for button in selected_buttons)
        button_combos.append([item for item in new_button_combos])
        last_button_combos = new_button_combos
        new_button_combos.clear()    
    
    return button_combos

def calculate_multiple_buttons(buttons_pressed: list[str], starting_number = 0) -> int:
    result = starting_number
    for button in buttons_pressed:
        result += calculate_button_result(button, result)
    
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
            print(generate_button_combos(possible_buttons, 3))

if __name__ == "__main__":
    program(debug=True)