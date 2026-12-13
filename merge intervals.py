# Problem: Merge Intervals
# Approach: Sorting
# Time Complexity: O(n log n)
# Space Complexity: O(n)

def merge(intervals):
    intervals.sort()
    result = []

    for start, end in intervals:
        if not result or result[-1][1] < start:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)

    return result


print(merge([[1,3], [2,6], [8,10], [15,18]]))
