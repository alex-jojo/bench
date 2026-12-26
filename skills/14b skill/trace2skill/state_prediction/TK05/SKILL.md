# Complete skill directory

## File SKILL.md

---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
Each valve affects only its designated tanks:
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

### Delta Application Process
1. Identify the specified valve and its assigned tanks
2. Compare the assigned tanks' levels to determine the case (HIGH, EQUAL, LOW)
3. Look up the delta vector from the rule table for this valve and case
4. Apply the delta **only to the assigned tanks**
5. Clamp all tank levels to ≥0 after applying changes
6. Ensure all four tank updates occur **simultaneously**

### Comparison Case-Dependent Deltas
Delta vectors are determined by the pre-action comparison case of the valve's assigned tanks:
1. Compare the left tank to the right tank (e.g., B vs C for V2)
2. Use HIGH, EQUAL, or LOW based on the comparison
3. Apply the corresponding delta vector from the rule table
Always cross-reference the comparison case with the valve's assigned tanks.

### Apply Changes Simultaneously
All tank level adjustments from a valve action must be applied at once. Intermediate state modifications (e.g., updating C during a V1 action) are invalid and will cause inconsistencies.

### Zero-Clamping Validation
After applying deltas, explicitly check for negative levels and clamp to zero. This must be done for all tanks, even if the before-state shows no negatives. Use: next_state[i] = max(0, before[i] + delta[i])

### Valve-Specific Delta Rules
- **V1 HIGH (A > B):** Delta [-1, +1, 0, 0] (e.g., [5,4,4,7] → [4,5,4,7])
- **V1 LOW (A < B):** Delta [+1, -1, 0, 0] (e.g., [3,5,4,7] → [4,4,4,7])
- **V2 HIGH (B > C):** Delta [0, -1, +1, 0] (e.g., [5,4,3,7] → [5,4,4,7])
- **V2 LOW (B < C):** Delta [0, +1, -1, 0] (e.g., [5,4,5,7] → [5,4,4,7])
- **V3 HIGH (C > D):** Delta [0, 0, -1, +1] (e.g., [5,4,5,3] → [5,4,4,4])
- **V3 LOW (C < D):** Delta [0, 0, +1, -1] (e.g., [4,5,4,8] → [4,5,5,7])
- **EQUAL cases:** No change (delta [0,0,0,0] for all valves)

### Validation Checkpoints
After calculating deltas, verify:
1. Only the valve's assigned tanks changed
2. All changes were applied simultaneously
3. No negative levels (set to 0 if needed)
4. At least one tank level changed (even if some deltas were zero)

See [transition-rules.md](references/transition-rules.md) for concrete examples of delta vectors per valve and comparison case.


## File references/transition-rules.md

---
name: transition-rules
description: Valve-specific state change patterns from success records
---

## Valve Transition Rules (Observed from Success Records)

### V1 Action (A and B)
- **Case: A < B (LOW)**  
  Change vector: [+1, -1, 0, 0]  
  Example: Before [3,5,4,7] → After [4,4,4,7]
- **Case: A > B (HIGH)**  
  Change vector: [-1, +1, 0, 0]  
  Example: Before [5,4,4,7] → After [4,5,4,7]
- **Case: A = B (EQUAL)**  
  Change vector: [0, 0, 0, 0]  
  Example: Before [6,3,3,5] → After [6,3,3,5]

### V2 Action (B and C)
- **Case: B < C (LOW)**  
  Change vector: [0, +1, -1, 0]  
  Example: Before [5,4,5,7] → After [5,4,4,7]
- **Case: B > C (HIGH)**  
  Change vector: [0, -1, +1, 0]  
  Example: Before [5,4,3,7] → After [5,4,4,7]
- **Case: B = C (EQUAL)**  
  Change vector: [0, 0, 0, 0]  
  Example: Before [6,3,3,5] → After [6,3,3,5]

### V3 Action (C and D)
- **Case: C < D (LOW)**  
  Change vector: [0, 0, +1, -1]  
  Example: Before [4,5,4,8] → After [4,5,5,7]
- **Case: C > D (HIGH)**  
  Change vector: [0, 0, -1, +1]  
  Example: Before [5,4,5,3] → After [5,4,4,4]
- **Case: C = D (EQUAL)**  
  Change vector: [0, 0, 0, 0]  
  Example: Before [6,4,6,6] → After [6,4,6,6]

### Failure Case Annotations
- **H16 Error**: V2 LOW case incorrectly modified A (should only affect B/C). V1 HIGH case incorrectly modified D (should only affect A/B).

