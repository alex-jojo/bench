---
name: state-prediction-tk08-h20
description: |
  Skill: Valve Effect Rules from Trajectory H20 (with comparison logic reuse)
---

### Skill: Valve Effect Rules from Trajectory H20

**Supported Rules:**
1. **V1 (A-B)**: When the comparison state for V1 is **LOW** (A < B), opening V1 decreases B by 1 and increases D by 1.  
   - Observed in steps 3, 4, 7, 8 of H20 (e.g., `[7,10,4,5]` → `[7,9,4,6]`).

2. **V2 (B-C)**: When the comparison state for V2 is **HIGH** (B > C), opening V2 increases B by 1 and decreases C by 1.  
   - Observed in steps 1, 2 of H20 (e.g., `[9,8,6,5]` → `[8,9,5,5]`).

3. **V3 (C-D)**: When the comparison state for V3 is **LOW** (C < D), opening V3 decreases C by 1 and increases D by 1.  
   - Observed in steps 5, 6 of H20 (e.g., `[7,8,4,7]` → `[6,8,3,8]`).

**Unresolved Cases:**
- No evidence for **V1 (HIGH)**, **V2 (LOW/EQUAL)**, or **V3 (HIGH/EQUAL)**. These remain untested and could have different effects.  
- No evidence for simultaneous changes to A or C in V1/V3, though trajectory H20 shows D changes for V1.  

**Applicability:**  
These rules apply strictly to the observed comparison states in H20. Other scenarios require further testing.

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening a valve | provides: comparison state (HIGH, LOW, EQUAL)]
2. Identify the target valve (V1, V2, or V3) and its connected tank pair:
   - V1: A (LEFT) and B (RIGHT)
   - V2: B (LEFT) and C (RIGHT)
   - V3: C (LEFT) and D (RIGHT)
3. Apply the specific action rules based on the comparison state returned by valve-comparison-logic:
   - For V1: If state is LOW, decrease B by 1 and increase D by 1.
   - For V2: If state is HIGH, increase B by 1 and decrease C by 1.
   - For V3: If state is LOW, decrease C by 1 and increase D by 1.

## Verification
Confirm that:
- The comparison state is correctly determined using valve-comparison-logic
- The action rules are applied based on the comparison state (LOW/HIGH)
- Observed examples match expected outcomes (e.g., `[7,10,4,5]` → `[7,9,4,6]` for V1-LOW)

## Constraints / Guardrails
- Relies on valve-comparison-logic for determining comparison states
- Only applies to observed comparison states in H20
- Does not handle untested scenarios (e.g., V1-HIGH, V2-LOW/EQUAL, V3-HIGH/EQUAL)
