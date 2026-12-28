

comparison_case is determined by comparing the assigned tanks of the valve: HIGH if left > right, EQUAL if equal, LOW if left < right.

If valve is V1 and comparison_case is HIGH (A > B), apply delta [1, 0, 0, 0]

If valve is V2 and comparison_case is HIGH (B > C), apply delta [0, 0, 1, -1]

If valve is V3 and comparison_case is HIGH (C > D), apply delta [0, 1, -1, 1]
