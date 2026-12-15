def max_avg(marks, k):
    if k <= 0 or k > len(marks):
        return None
    window_sum = sum(marks[i] for i in range(k))
    max_sum = window_sum
    for i in range(k, len(marks)):
        window_sum += window_sum + marks[i] - marks[i-k]
        max_sum = max(max_sum, window_sum)
    return max_sum / k

marks = [70, 80, 90, 60, 50, 100]
k = 3
result = max_avg(marks, k)
print("Maximum average:", result)