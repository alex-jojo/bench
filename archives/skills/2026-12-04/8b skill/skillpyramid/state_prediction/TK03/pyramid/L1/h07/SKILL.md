---
name: state-prediction-tk03-h07
description: |
  Handles unresolved valve comparison cases using shared adjustment logic
---

### Skill: Valve Effects with Unresolved Case Handling

**Purpose**  
Applies deterministic level changes to tanks based on pre-valve comparisons for V1 (A-B), V2 (B-C), and V3 (C-D), using shared logic for resolved cases and retaining task-specific rules for unresolved scenarios.

**When to Use**  
- When a valve is opened exactly once, with changes applied simultaneously to all four tanks.  
- When the comparison between connected tanks is known (HIGH, EQUAL, LOW).  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Valve action (V1, V2, V3)  
- Pre-action comparison result (HIGH, EQUAL, LOW)  

**Workflow**  
1. Determine the comparison (HIGH, EQUAL, LOW) between the connected tanks for the specified valve.  
2. [reuse skill: valve-comparison-adjustment | when: comparison is known | provides: deterministic adjustments]  
3. For unresolved cases (V1 EQUAL, V1 LOW, V2 HIGH, V3 HIGH), apply the following rules:  
   - **V1 EQUAL (A = B):** No change.  
   - **V1 LOW (A < B):** Increase B by 1.  
   - **V2 HIGH (B > C):** Increase D by 1.  
   - **V3 HIGH (C > D):** Decrease C by 1.  

**Verification**  
- Confirm changes are applied simultaneously to all tanks.  
- Clamp negative levels to zero (e.g., if A=0 and V1 is HIGH, A becomes 1).  

**Constraints / Guardrails**  
- Only applies to resolved comparison cases (HIGH/LOW/EQUAL with observed patterns) or explicitly defined unresolved cases.  
- Assumes the specified valve is the only one opened.  

**Output**  
- Updated tank levels [A, B, C, D] after applying the valve's deterministic adjustments.
