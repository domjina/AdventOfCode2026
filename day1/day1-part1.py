def solution(l: list):
    count = {}
    for e in l:
        if e not in count:
            count[e] = 0
        count[e] += 1
    count = list(count.items())
    count.sort(key=lambda x: -x[1])

    top_n = [i[0] for i in count[:3]]

    ans = 1
    for e in top_n:
        ans *= e
    return ans

inp = []
with open("day1/input1.txt", "r") as f:
    for l in f.readlines():
        inp.append(int(l))

print(solution(inp))
