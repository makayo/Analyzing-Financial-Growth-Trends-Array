def analyze_growth_trends(growthPercentages):
    n = len(growthPercentages)
    result = [0] * n
    left, right = 0, n - 1
    pos = n - 1

    while left <= right:
        if abs(growthPercentages[left]) > abs(growthPercentages[right]):
            result[pos] = growthPercentages[left] ** 2
            left += 1
        else:
            result[pos] = growthPercentages[right] ** 2
            right -= 1
        pos -= 1

    return result
