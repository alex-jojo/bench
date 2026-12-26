

## Sequential Valve Strategy
Follow this order to systematically adjust the system:
1. Use V1 to balance A-B
2. Use V2 to balance B-C
3. Use V3 to balance C-D

This sequence ensures progressive stabilization from left to right across the tank chain.

## Valve Selection Rules
Always compare the relevant tanks before opening a valve:
- V1 (A-B): If A > B (HIGH), decrease A; if A < B (LOW), increase A; if EQUAL, no change.
- V2 (B-C): If B > C (HIGH), decrease B; if B < C (LOW), increase B; if EQUAL, no change.
- V3 (C-D): If C > D (HIGH), decrease C; if C < D (LOW), increase C; if EQUAL, no change.

## Budget Optimization Strategy
Prioritize valves that directly address the largest discrepancies between current and goal states. Avoid redundant operations that do not move tanks closer to their target levels.

## Termination Check Protocol
After each valve operation, immediately verify if all tanks match the goal state. If so, stop the process and return the result.
