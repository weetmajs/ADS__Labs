def bucket_sort(arr):
    b = [[] for _ in range(11)]
    for s in arr:
        idx = int(s.rate() * 10)
        if idx > 10:
            idx = 10
        b[idx].append(s)
    for bucket in b:
        for i in range(1, len(bucket)):
            x = bucket[i]
            j = i - 1
            while j >= 0 and bucket[j].rate() > x.rate():
                bucket[j + 1] = bucket[j]
                j -= 1
            bucket[j + 1] = x
    res = []
    for bucket in b:
        res.extend(bucket)
    return res
