# Complete skill directory

## File SKILL.md

---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Comparison Case Rules
For valve Vx, compare its two assigned tanks (e.g., V1 compares A and B). Use HIGH (left > right), EQUAL (match), or LOW (left < right) based on pre-action values.

### Delta Application
Apply delta vector only to tanks assigned to the opened valve. Never modify unassigned tanks. Apply all changes simultaneously, clamping to zero if negative.

### Validation Checklist
1. Confirm valve assigned tanks match comparison case.
2. Apply delta vector only to valve's assigned tanks.
3. Ensure delta vector consistency across steps for same valve/comparison case.

### Delta Table (example)
V1-Low: [0, -1, 0, +1]
V2-High: [0, +1, -1, 0]
V3-Low: [0, 0, -1, +1]

- [Delta Table](references/transition-rule-evidence.md#Delta Table)


### Strategy 1: Iterative Valve Application
Repeatedly use same valve to refine tank levels toward goal. Apply valves multiple times if delta vector impacts multiple tanks.

### Strategy 2: Proximity-Based Selection
Choose valves targeting tanks closest to goal. Prioritize valves influencing tanks with high variance from target state.

### Strategy 3: Universal Delta Application
Valve effects apply to all tanks even if valve is assigned to only two. Track how each valve's delta vector impacts all four tanks.

Prioritize valves affecting target tank (e.g., V1 for A/B, V2 for B/C). Apply changes in sequence aligned with goal state. Check budget after each valve use.


### Step 1: Identify Valve
Use comparison between connected tanks to select valve (V1: A-B, V2: B-C, V3: C-D). For example, V1 opens when A < B (LOW), A = B (EQUAL), or A > B (HIGH).

### Step 2: Determine Comparison Case
Compare two tanks connected to the valve. Use HIGH (left > right), EQUAL (match), or LOW (left < right) to select comparison_case.

### Step 3: Apply Delta Vector
Look up delta vector for valve and comparison_case. Apply same delta to all four tanks [A, B, C, D] simultaneously. Example: V2's [0, +1, -1, 0] when B < C.

### Step 4: Clamp to Zero
Set all values to max(0, before[i] + delta[i]) to ensure nonnegativity.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

# Transition Rule Evidence

## Delta Table
- V1-Low: [0, -1, 0, +1]
- V1-High: [0, +1, 0, -1]
- V1-EQUAL: [0, 0, 0, 0]

- V2-Low: [0, 0, -1, +1]
- V2-High: [0, +1, -1, 0]
- V2-EQUAL: [0, 0, 0, 0]

- V3-Low: [0, 0, 0, +1]
- V3-High: [0, 0, -1, 0]
- V3-EQUAL: [0, 0, 0, 0]

