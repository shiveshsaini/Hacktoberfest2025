def xyz(a,b,c,d):
    if a > b:
        a, b = b, a
    if c > d:
        c, d = d, c
    return (a < c < b < d) or (c < a < d < b)
t = int(input())
for _ in range(t):
    a,b,c,d = map(int, input().split())
    if xyz(a,b,c,d):
        print("YES")
    else:
        print("NO")
