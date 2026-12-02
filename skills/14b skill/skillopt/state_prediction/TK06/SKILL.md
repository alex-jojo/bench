

## Valve-Specific Change Rules

Each valve applies specific changes based on the comparison between its assigned tanks:

- **V1 (A-B)**:
  - HIGH (A > B): A increases by 1, B unchanged
  - EQUAL: B decreases by 1, A unchanged
  - LOW (A < B): A decreases by 1, B unchanged

- **V2 (B-C)**:
  - HIGH (B > C): C increases by 1, B unchanged
  - EQUAL: B decreases by 1, C unchanged
  - LOW (B < C): B increases by 1, C unchanged

- **V3 (C-D)**:
  - HIGH (C > D): C decreases by 1, D increases by 1
  - EQUAL: D decreases by 1, C unchanged
  - LOW (C < D): C increases by 1, D unchanged

## Zero-Boundary Handling
After any valve operation, explicitly check all tank levels. If any level would fall below zero, clamp it to zero as per system rules.

## Goal Verification Protocol
After every action, immediately check if the current state exactly matches the target state. If so, terminate the sequence to avoid unnecessary steps and potential overshooting.

## Budget-Aware Adjustment Strategy
1. Calculate minimum steps required to reach goals based on current/target differences
2. Avoid valves that would increase tanks already above target unless necessary for balancing
3. Use valves that can correct overshoots even if they affect other tanks
