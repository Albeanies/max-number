def max_list(n):
    if n == 0:
        return len(max(n))
    else:
        return max(n[0], max_list(n[1:]))

print(max_list(139, 48, 86))