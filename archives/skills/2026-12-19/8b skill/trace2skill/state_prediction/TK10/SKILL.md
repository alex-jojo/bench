# Complete skill directory

## File SKILL.md

---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Comparison Case Determination
1. Compare tank pairs (A-B for V1, B-C for V2, C-D for V3) using BEFORE values
2. Use HIGH if left > right, EQUAL if equal, LOW if left < right

### Delta Application
1. Apply the valve's fixed delta vector to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])
2. Use these vectors:
   - V1: HIGH [1,0,-1,1], EQUAL [0,0,0,0], LOW [-1,0,1,-1]
   - V2: HIGH [1,-1,0,-1], EQUAL [0,0,0,0], LOW [-1,1,0,1]
   - V3: HIGH [0,0,1,-1], EQUAL [0,0,0,0], LOW [0,0,-1,1]
3. Validate alignment with valve's assigned tanks before applying changes

### Iterative Strategies
1. Prioritize valves connecting tanks with largest discrepancies
2. Reuse valves for multi-directional adjustments (e.g., V3 for D in LOW → HIGH cases)
3. Sequence valves (e.g., V3 → V2 → V3 → V1) for precise control
4. Always clamp values: next_state[i] = max(0, before[i] + delta[i])

### Budget Monitoring
Stop immediately once the goal is achieved to prevent undoing progress. If budget is exhausted before meeting the goal, document the shortfall.


## Transition rules

## Reference Links
- [Valve Iteration Patterns](references/valve-iteration.md)
- [Dependency Sequencing](references/dependency-sequencing.md)
- [Transition Rule Evidence](references/transition-rule-evidence.md)

## File references/dependency-sequencing.md

## Dependency Sequencing
For interdependent tanks:
1. Resolve downstream tanks first (e.g., D via V3 before B via V2)
2. Prioritize valves affecting multiple tanks (e.g., V2 for B-C interactions)
3. Verify state stability after each valve application before proceeding

## File references/transition-rule-evidence.md

## Transition Rule Evidence
### Successful Delta Patterns
- V1 LOW: [0, 0, +1, +1]
- V2 HIGH: [-1, 0, -1, 0]
- V3 EQUAL: [0, 0, 0, 0]

### Cascading Effects
Always plan for unintended tank changes (e.g., V1 LOW affects D). Use subsequent valve actions to compensate.

## File references/valve-iteration.md

## Valve Iteration Patterns
When iterative adjustments are needed:
1. Apply the same valve multiple times, recalculating comparison cases after each application
2. Monitor tank levels to avoid overshooting goals
3. Use this for precise control when deltas require multiple steps (e.g., V1 applied three times to adjust B)

