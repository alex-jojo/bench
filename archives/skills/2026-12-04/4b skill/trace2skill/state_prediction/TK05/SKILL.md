---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Usage
Each valve must be opened exactly once. Reusing valves invalidates constraints.

### Tank Assignments
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D
Effects apply only to assigned tanks.

### Comparison Verification
Always verify the comparison (HIGH/EQUAL/LOW) between the two tanks controlled by the valve **before** applying its effect. Valve changes must strictly match the pre-opening comparison result.

### Valve Behavior Rules

- **V1 (A/B):**
  - HIGH (A > B): A decreases by 1, B increases by 1
  - LOW (A < B): A increases by 1, B decreases by 1
  - EQUAL: No change

- **V2 (B/C):**
  - HIGH (B > C): B decreases by 1, C increases by 1
  - LOW (B < C): B increases by 1, C decreases by 1
  - EQUAL: No change

- **V3 (C/D):**
  - HIGH (C > D): C decreases by 1, D increases by 1
  - LOW (C < D): C increases by 1, D decreases by 1
  - EQUAL: No change

### Delta Application
Apply changes simultaneously to all affected tanks. Clamp negative values to zero after adjustments.

### Sequential Strategy
Apply valves in order: V1 → V3 → V2 for systematic balance. For iterative adjustments: V2 → V3 → V1 → V1 → V3 → V2.

### Budget Check
Track remaining budget and select valves that balance level changes with resource constraints.

### Valve Selection
Prioritize valves affecting tanks needing elevation (e.g., V2 when B/C are below goal). Use V1 for EQUAL A/B, V3 for HIGH C/D.

### Transition Steps
1. Compare assigned tanks before activation (e.g., V3 checks C vs D)
2. Apply valve effect based on comparison result
3. Clamp negative values to zero
4. Validate final state against goals
