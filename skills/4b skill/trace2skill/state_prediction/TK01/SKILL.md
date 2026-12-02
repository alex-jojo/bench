---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Behavior Rules
- For any valve action:
  1. Compare assigned tanks (e.g., V1: A/B, V2: B/C, V3: C/D)
  2. Use:
    - LOW: reduce left, increase right
    - EQUAL: increment right by 1
    - HIGH: reduce right, increase left

### Repeated EQUAL Actions
- When a valve's assigned tanks are EQUAL, repeating the action increments the right tank by 1 each time.

### Valve Effect Rules
For each valve opening:
- **V1 (A-B)**: Compare A and B.
  - HIGH (A > B): A += 1, B remains.
  - EQUAL (A = B): A += 1, B += 1.
  - LOW (A < B): B -= 1, A remains.

- **V2 (B-C)**: Compare B and C.
  - HIGH (B > C): B += 1, C remains.
  - EQUAL (B = C): B += 1, C += 1.
  - LOW (B < C): C -= 1, B remains.

- **V3 (C-D)**: Compare C and D.
  - HIGH (C > D): C += 1, D remains.
  - EQUAL (C = D): C += 1, D += 1.
  - LOW (C < D): D -= 1, C remains.

### Validation and Sequential Targeting
1. After applying changes, verify all tank levels are non-negative. If negative, set to zero.
2. Follow sequential targeting: Open V3 (C-D), then V2 (B-C), then V1 (A-B) to systematically adjust tanks.
3. Adaptively select valves based on current comparisons. Prioritize valves where tank comparisons indicate the most impactful change.

### Scope Enforcement
1. Valve effects must only modify assigned tanks (e.g., V2 affects B and C only).
2. Verify no changes to non-assigned tanks (e.g., D is untouched for V2).

### Budget Awareness
1. Check budget status before executing actions to avoid premature exhaustion.
2. Prioritize actions that directly advance the goal; avoid redundant valve openings.

### Verification Checklist
1. Confirm valve effect matches the comparison of its two tanks.
2. Ensure changes are applied simultaneously to all affected tanks.
3. Clamp negative values to zero after all changes.
4. Verify the final state aligns with the goal's direction (e.g., A/B need growth).
