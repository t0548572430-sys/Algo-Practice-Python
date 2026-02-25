def max_sum_subarray(arr):
    if not arr:
        return 0

    current_max = arr[0]
    global_max = arr[0]

    for i in range(1, len(arr)):
        current_max = max(arr[i], current_max + arr[i])
        if current_max > global_max:
            global_max = current_max

    return global_max


class SmartArray:
    def __init__(self, size):
        self.data = [{'value': 0, 'timestamp': 0} for _ in range(size)]
        self.counter = 0
        self.all_value = 0
        self.all_timestamp = -1

    def set(self, key, val):
        self.counter += 1
        self.data[key] = {'value': val, 'timestamp': self.counter}

    def set_all(self, val):
        self.counter += 1
        self.all_value = val
        self.all_timestamp = self.counter

    def get(self, key):
        if self.all_timestamp > self.data[key]['timestamp']:
            return self.all_value
        return self.data[key]['value']


def minimize_removals(arr):
    n = len(arr)
    if n == 0:
        return 0
    dp = [1] * n

    for i in range(1, n):
        for j in range(i):
            if arr[i] >= arr[j]:
                dp[i] = max(dp[i], dp[j] + 1)

    max_kept = max(dp)
    return n - max_kept


def count_subarrays_with_sum(arr, x):
    count = 0
    current_sum = 0
    prefix_sums = {0: 1}

    for num in arr:
        current_sum += num

        if (current_sum - x) in prefix_sums:
            count += prefix_sums[current_sum - x]

        prefix_sums[current_sum] = prefix_sums.get(current_sum, 0) + 1

    return count


def calculate_minimum_eggs(n, t, s):
    worst_case_no_toy = n - t
    worst_case_no_sticker = n - s

    return max(worst_case_no_toy, worst_case_no_sticker) + 1




