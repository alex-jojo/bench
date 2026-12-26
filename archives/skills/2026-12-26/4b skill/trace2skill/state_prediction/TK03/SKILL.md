---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Step 1: Identify Valve
Specify the valve (V1/V2/V3) and its assigned tanks (A/B for V1, B/C for V2, C/D for V3).

### Step 2: Determine Comparison Case
Compare the assigned tanks:
- HIGH if left > right
- EQUAL if they match
- LOW if left < right

### Step 3: Apply Delta Vector
Use the valve's pre-recorded delta for the comparison case (e.g., V1's [1,0,0,0] for A>B). Apply this vector to all four tanks simultaneously.

### Step 4: Clamp to Zero
After applying deltas, set any tank level below zero to zero.

⚠️ Note: Delta vectors apply uniformly to all tanks, even if not directly controlled by the valve.

### Valve Processing Workflow
1. **Valve Identification**: Select V1 (A/B), V2 (B/C), or V3 (C/D) based on the specified action.
2. **Comparison Analysis**: Compare assigned tanks (e.g., V2 compares B and C) using [HIGH, EQUAL, LOW] criteria: LEFT > RIGHT = HIGH, EQUAL, LEFT < RIGHT = LOW.
3. **Delta Lookup**: Retrieve delta vector from rules[action][comparison_case] (e.g., V2 in EQUAL case applies [-1, 0, -1, 0]).
4. **Simultaneous Update**: Apply delta to all tanks: next_state[i] = max(0, before[i] + delta[i]).
5. **Goal Orientation**: Prioritize valves affecting goal-relevant tanks (e.g., V1 for A/B when A=8). Example: V3 in EQUAL (C=D) applies [0, 0, -1, 0] to all tanks.

### Example Cases
- V2 LOW case: B=0, C=8 → delta [-1, +1]. Clamp to zero if negative.
- V1 HIGH case: A=5, B=3 → delta [+1, +1].
- V3 EQUAL case: C=4, D=4 → delta [0, 0].


## Valve Assignment Rules

### Valve Assignment Rules
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

Use these assignments to determine comparison cases and delta application scope.