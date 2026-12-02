---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Comparison Logic
When a valve opens, compare its two connected tanks:
- **HIGH (left > right):** Left tank decreases by 1, right tank increases by 1
- **EQUAL (left = right):** Right tank increases by 1
- **LOW (left < right):** Left tank increases by 1, right tank decreases by 1

### Enforcement Rules
- **Scope Check**: Only modify tanks explicitly assigned to the valve (e.g., V1 affects A/B, V2 affects B/C, V3 affects C/D). Other tanks must remain unchanged.
- **Single Use**: Track valve usage to ensure each valve is opened exactly once.
- **Transition Validation**: After applying a valve's effect, verify that only its designated tanks have changes.

### Application Steps
1. For the opened valve, compare the two associated tanks.
2. Apply effects based on comparison state (HIGH/EQUAL/LOW).
3. All changes occur simultaneously.
4. Clamp negative values to zero.

### Sequential Valve Ordering
Follow this sequence: activate V3 when C=D, V2 when B>C, and V1 when A>B. Always check adjacent tank comparisons (A-B, B-C, C-D) before valve activation. Minimize level changes to preserve budget; only adjust tanks that are LOW relative to their neighbor.

### Target Tank Prioritization
Focus on the target tank (D) by using the valve directly affecting it (V2). This ensures efficient progress toward the goal. Apply the same valve multiple times to achieve incremental changes in the target tank. Repeated use of V2 worked for increasing D from 9 to 14.

### Budget-Aware Prioritization
Prioritize valves that directly contribute to the goal state to conserve budget.

### Secondary Effects Monitoring
Repeated valve use may cause unintended changes in non-assigned tanks. Monitor all tanks for secondary effects.
