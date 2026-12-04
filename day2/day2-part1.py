def solution(path: str):
    repeating_pattern = ["r", "o", "y", "g", "b", "v", "r"]
    num_of_steps = 0
    curr_index = 0
    prev_char = ""
    if path[0] == "r":
        num_of_steps += 6
        path = path[1:]
        prev_char = "r"
    for char in path:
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



def testing(file_location: str, sol) -> None:
    with open(file_location, "r") as f:
        inp = f.readline()
        ans = solution(inp)
        print(f"Ans: {ans}")
        print(ans == sol)



testing("day2/test1.txt", 16)
testing("day2/test2.txt", 11)
testing("day2/test3.txt", 30)
testing("day2/test4.txt", 35)



with open("day2/input.txt", "r") as f:
    inp = f.readline()
    ans = solution(inp)
    print(f"Ans: {ans}")
