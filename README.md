# Algorithmic Problem-Solving (Python)

This repository contains optimized solutions for various algorithmic challenges and data structure design problems. The solutions focus on time and space complexity, following "Clean Code" principles.

## 📝 Problems Included

### 1. Maximum Sum Subarray (Kadane's Algorithm)
Finds the contiguous subarray within a one-dimensional array of numbers which has the largest sum.
- **Time Complexity:** $O(n)$
- **Space Complexity:** $O(1)$

### 2. Smart Array with O(1) SetAll
[cite_start]Implementation of a data structure that supports `Set`, `Get`, and a global `SetAll` operation, all in constant time. [cite: 1]
- [cite_start]**Key Logic:** Uses a global `Timestamp` and a `Counter` to track the most recent updates. [cite: 1]
- [cite_start]**Time Complexity:** $O(1)$ for all operations. [cite: 1]

### 3. Longest Non-Decreasing Subsequence
Calculates the minimum number of elements to remove from a list to make it non-decreasing.
- **Approach:** Dynamic Programming.
- **Time Complexity:** $O(n^2)$ (Optimizable to $O(n \log n)$).

### 4. Subarray Sum Equals X
Finds the total number of continuous sub arrays whose sum equals a specific value `X`.
- **Approach:** Prefix Sum with Hash Map optimization.
- **Time Complexity:** $O(n)$

### 5. Surprise Eggs (Worst-Case Guarantee)
Determines the minimum number of items needed to guarantee at least one of each category (Toy and Sticker) based on a worst-case scenario.
- **Logic:** `max(worst_case_no_toy, worst_case_no_sticker) + 1`
- **Complexity:** $O(1)$

## 🚀 How to Run
Each solution is implemented as a standalone Python function. You can run them using:
```bash
python solution_name.py