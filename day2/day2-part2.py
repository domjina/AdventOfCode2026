def solution(path: str):
    repeating_pattern = ["r", "o", "y", "g", "b", "v", "r"]
    maximised_path = ""
    count = {}
    for e in path:
        count[e] = count.get(e, 0) + 1

    for e in repeating_pattern[:0:-1]:
        maximised_path = maximised_path + (e * count.get(e, 0))

    num_of_steps = 0
    curr_index = 0
    prev_char = ""
    if maximised_path[0] == "r":
        num_of_steps += 6
        maximised_path = maximised_path[1:]
        prev_char = "r"
    for char in maximised_path:
        if char == prev_char:
            num_of_steps += 6
            continue
        while repeating_pattern[curr_index] != char:
            curr_index += 1
            if curr_index >= len(repeating_pattern)-1:
                curr_index = 0
            num_of_steps += 1
        prev_char = char
    return num_of_steps

with open("day2/input.txt", "r") as f:
    inp = f.readline()
    ans = solution(inp)
    print(f"Ans: {ans}")
