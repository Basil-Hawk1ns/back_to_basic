# Take a list of numbers as input and sort it in ascending order without using `sort()` or `sorted()`.


l=[4,2,3]

for i in range(0,len(l)):            # how many passes? (hint: n - 1 is enough)
    for j in range(i+1,len(l)):        # compare l[j] and l[j+1]; where should j stop so j+1 doesn't go out of range?
        if l[i]> l[j]:     # which symbol: > or < ?
            l[i], l[j] =l[j],l[i]

print(l)