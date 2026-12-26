

## Valve Behavior Rules
Each valve applies fixed changes based on the comparison between its assigned tanks:
- **V1 (A-B)**:
  - HIGH (A > B): A -= 1, B += 1
  - EQUAL: No change
  - LOW (A < B): A += 1, B -= 1
- **V2 (B-C)**:
  - HIGH (B > C): B -= 1, C += 1
  - EQUAL: No change
  - LOW (B < C): B += 1, C -= 1
- **V3 (C-D)**:
  - HIGH (C > D): C -= 1, D += 1
  - EQUAL: No change
  - LOW (C < D): C += 1, D -= 1

All changes occur simultaneously. Negative levels are clamped to 0.

## Comparison-Driven Decision Making
For each valve, evaluate the current comparison state of its assigned tanks. Only select valves where the predicted change aligns with the goal state requirements.

## Interdependent Adjustments
When operating a valve, account for its effect on two tanks simultaneously, and plan follow-up adjustments to correct any unintended changes.

## Valve Selection Priority
Choose valves that directly impact tanks needing the most adjustment, considering both the current state and the target configuration.
