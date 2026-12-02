---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments
- V1: A & B
- V2: B & C
- V3: C & D

### Validation Step
Before applying valve effects, verify only the specified valve's assigned tanks are modified. Do not alter unassigned tanks.

### Valve Uniqueness
Each valve must be opened exactly once. Reuse is prohibited.

### Comparison Logic
For the opened valve, compare its assigned tanks (left vs right) **before** opening. Apply effects based on this comparison:
- HIGH (left > right): V1 decreases A/B by 1, V2 decreases B/C by 1, V3 decreases C/D by 1
- LOW (left < right): V1 increases A/B by 1, V2 increases B/C by 1, V3 increases C/D by 1
- EQUAL (left = right): No effect

### V3 Specific Rules
For V3 (C/D): if C=D → +1C/-1D; if C>D → +1D/-1C; if C<D → +1C/-1D

### Budget Feasibility
Verify goal achievability before steps. If unachievable within budget, stop immediately.

### Sequential Impact Tracking
After each valve operation, check all tanks for unexpected changes. For V2, explicitly confirm tank D remains unchanged.


### Valve Behavior Rules

- **V1 (A-B)**: If A == B: balance (A+1, B-1) or (A-1, B+1). If A > B: lower A (A-1, B). If A < B: raise B (A, B+1).
- **V2 (B-C)**: If B == C: balance (B+1, C-1) or (B-1, C+1). If B > C: lower B (B-1, C). If B < C: raise C (B, C+1).
- **V3 (C-D)**: If C == D: balance (C+1, D-1) or (C-1, D+1). If C > D: lower C (C-1, D). If C < D: raise D (C, D+1).


### Transition Validation
1. Confirm valve affects correct tank pairs
2. Check no valve is opened more than once
3. Apply changes simultaneously to all affected tanks
4. Clamp negative values to zero

### Example: V3 on [6,3,6,5] (C=6, D=5)
- HIGH comparison (C > D) → Apply V3's HIGH rule (e.g., C-1, D+0)
- EQUAL comparison (C = D) → Apply V3's EQUAL rule (e.g., C+0, D+0)
- LOW comparison (C < D) → Apply V3's LOW rule (e.g., C+1, D-0)


### Adjustment Rules
- **HIGH**: When left > right, left tank decreases by 1, right remains unchanged
- **LOW**: When left < right, left increases by 1, right decreases by 1
- **EQUAL**: Split adjustment between connected tanks (reduce one, increase other)

### Valve-Tank Pairing
Valve effects are determined by its assigned tanks' comparison (V1:A/B, V2:B/C, V3:C/D). Indirect effects (e.g., V2 impacting D) follow the same comparison logic as its assigned pair.


### Step-by-Step Adjustment Rules
1. For the active valve, compare the two affected tanks (left > right = HIGH, equal = EQUAL, left < right = LOW). 
2. Apply the valve's predefined effect based on the comparison result.
3. Balance tank levels by adjusting higher tanks down or lower tanks up to match target goals.
4. Handle asymmetric valve effects: HIGH comparisons may trigger different adjustments for V1 vs V3.

## Validation Check
Verify all tank levels are non-negative after adjustments. If negative, set to zero.
