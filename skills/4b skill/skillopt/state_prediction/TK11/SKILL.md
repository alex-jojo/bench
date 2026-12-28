

For valve V1:
- If comparison_case is HIGH, delta = [0, +1, 0, 0]
- If comparison_case is EQUAL, delta = [-1, +1, 0, 0]
- If comparison_case is LOW, delta = [ +1, -1, 0, +1 ]

For valve V2:
- If comparison_case is HIGH, delta = [0, 0, 0, -1]
- If comparison_case is LOW, delta = [0, -1, 0, +1]

For valve V3:
- If comparison_case is HIGH, delta = [0, -1, -1, +1]
- If comparison_case is EQUAL, delta = [0, -1, +1, -1]
- If comparison_case is LOW, delta = [0, +1, 0, 0]

Ordered decisions: valve must be selected exactly once per task. If a valve is chosen again, it is invalid. Prior selection of a valve excludes it from future choices.
