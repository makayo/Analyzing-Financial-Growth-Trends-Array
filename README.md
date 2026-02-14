# 📘 Analyzing Financial Growth Trends

## 📌 Overview

This project processes a sorted list of yearly revenue growth percentages and returns a sorted list of squared values.

Squaring the values highlights the magnitude of growth or decline while removing the sign, which is useful for analyzing volatility in financial data.

The repository includes:

- A clear problem description
- A flowchart illustrating the algorithm
- Normal and edge case unit tests
- Two algorithmic approaches (O(n log n) and O(n))
- A comparison explaining why the algorithm was optimized
- Time and space complexity analysis

---

## 🧩 Problem Description

You are given a sorted array of integers:

```
growthPercentages
```

Each integer represents a yearly revenue growth percentage (negative values indicate decline).

The task is to return a new array containing the squared values, sorted in non-decreasing order.

---

## 🧮 Examples

### Example 1

Input: `[-5, -2, 0, 3, 10]`  
Squared: `[25, 4, 0, 9, 100]`  
Output: `[0, 4, 9, 25, 100]`

### Example 2

Input: `[-8, -3, 2, 4, 12]`  
Squared: `[64, 9, 4, 16, 144]`  
Output: `[4, 9, 16, 64, 144]`

---

## 🛠️ Solution Approaches

### 1️⃣ Initial Approach — O(n log n)

The simplest solution:

```python
def analyze_growth_trends(growthPercentages):
    return sorted(x * x for x in growthPercentages)
```

**Explanation:**

- Squaring each value is O(n)
- Sorting the squared values is O(n log n)

**Strengths:**

- Very simple
- Easy to read
- Uses built-in Python features

**Limitations:**

- Sorting dominates runtime
- Does not leverage the fact that input is already sorted

---

### 2️⃣ Optimized Approach — O(n) Two-Pointer Method

Because the input array is sorted, the largest squared values come from either:

- The leftmost element (most negative)
- The rightmost element (most positive)

By comparing absolute values at both ends, we can fill the result array from right to left in a single pass.

**Implementation:**

```python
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
```

---

## 🔄 Flowchart — Optimized O(n) Algorithm

```
        ┌------------------------┐
        │  left = 0              │
        │  right = n - 1         │
        │  pos = n - 1           │
        └------------┬-----------┘
                     ▼
        ┌------------------------┐
        │ Compare abs(left) vs   │
        │ abs(right)             │
        └------------┬-----------┘
                     ▼
        ┌------------------------┐
        │ Place larger square at │
        │ result[pos]            │
        └------------┬-----------┘
                     ▼
        ┌------------------------┐
        │ Move pointer inward    │
        │ pos -= 1               │
        └------------┬-----------┘
                     ▼
        ┌------------------------┐
        │ Repeat until left >    │
        │ right                  │
        └------------------------┘
```

---

## ⚖️ Comparison of Both Approaches

| Feature                     | O(n log n) Approach | O(n) Two-Pointer Approach |
| --------------------------- | ------------------- | ------------------------- |
| Time Complexity             | O(n log n)          | O(n)                      |
| Space Complexity            | O(n)                | O(n)                      |
| Uses sorted input?          | No                  | Yes                       |
| Code complexity             | Very simple         | Slightly more involved    |
| Performance on large arrays | Slower              | Faster                    |

**Why the algorithm was optimized:**  
The initial approach was correct but not optimal. The input is already sorted, so sorting again is unnecessary. The two-pointer method leverages this structure to achieve linear time, making it more efficient for larger datasets.

---

## 🧪 Unit Tests

The project includes at least **three normal cases** and **three edge cases**:

### Normal Cases

- Positive integers
- Mixed negative, zero, and positive values
- Lists including zero

### Edge Cases

- Empty list
- Single value
- All negative values

Run the tests with:

```bash
python -m unittest -v
```

---

## ⏱️ Time & Space Complexity

### O(n log n) version

- Time: O(n log n)
- Space: O(n)

### O(n) optimized version

- Time: O(n)
- Space: O(n)

---

## ✔️ Summary

This project provides:

- A correct and optimized solution for generating sorted squared values
- A clear explanation of both algorithmic approaches
- A comparison showing why the optimized method is preferred
- A complete suite of normal and edge case tests
- A flowchart illustrating the optimized algorithm
