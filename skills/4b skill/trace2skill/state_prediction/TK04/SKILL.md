# Complete skill directory

## File SKILL.md

---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Tank Mapping
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

### Valve Usage Constraints
- Each valve must be opened exactly once. Reusing a valve violates task rules.
- Only the specified valve's assigned tanks are modified; others remain unchanged.

### Comparison-Based Effects
When opening a valve, compare its assigned tanks **before** the action:
- **HIGH (left > right):**
  - V1 (A-B): A +1, B -1
  - V2 (B-C): B +1, C -1
  - V3 (C-D): C +1, D -1
- **EQUAL (left = right):**
  - V1 (A-B): A +1, B +1
  - V2 (B-C): B +1, C +1
  - V3 (C-D): C +1, D +1
- **LOW (left < right):**
  - V1 (A-B): A +1, B -1
  - V2 (B-C): B -1, C +1
  - V3 (C-D): C +1, D -1

### Post-Action Clamping
After applying changes, set all tanks to ≥0 (zero or higher).

### Valve Comparison Rules
- **HIGH** (left > right): Decrease left tank by 1, increase right tank by 1
- **EQUAL** (left = right): Increase right tank by 1
- **LOW** (left < right): Increase left tank by 1, decrease right tank by 1

### Valve Effect Logic
When applying a valve:
1. Compare left and right tanks in its control range
2. Apply effect based on comparison:
   - HIGH: Left tank decreases by 1
   - EQUAL: Left tank decreases by 1
   - LOW: Right tank increases by 1

### Valve Application Order
Apply valves in sequence: V1 (A-B), then V2 (B-C), then V3 (C-D) to systematically balance tanks.

### Verification Checklist
Before applying a valve, verify:
- Current comparison state (HIGH/EQUAL/LOW) of its controlled tanks
- No overlapping valve effects from previously applied valves
- Resulting tank levels remain non-negative

### Target-Focused Valve Selection
Prioritize valves directly addressing tanks below the goal (e.g., V3 for D). Use valves affecting overlapping tanks (e.g., V1/V2 for B) to fine-tune intermediate values.

### Iterative Application
If repeating the valve, track tank values to ensure comparison conditions remain valid for incremental progress.

### Valve Sequence Guidance
Follow this order for systematic progress: B (V2) → C (V2/V3) → D (V3). Before opening any valve, compare the assigned tanks' levels (left vs right) to determine the valve's effect. Use HIGH/EQUAL/LOW to guide changes.

Refer to [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed comparison-based valve effect rules.

⚠️ Common mistake: V3 affects C/D only. Never modify B when V3 is open.


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Valve Selection Logic
- V1: Compare A and B. Use when A > B (HIGH), A = B (EQUAL), or A < B (LOW).
- V2: Compare B and C. Use based on their comparison state.
- V3: Compare C and D. Use based on their comparison state.

### Valve Effect Adaptation
- If C > D (HIGH), V3 increases D by +1. If C = D (EQUAL), V3 increases D by 0. If C < D (LOW), V3 decreases D by -1.

### Validation
After each valve application, check all tanks. Set any negative level to zero.

