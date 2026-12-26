---
name: valve-comparison-effects
description: |
  Predicts tank level changes after opening a valve based on tank comparisons (HIGH, EQUAL, LOW) with simultaneous adjustments and zero-bound constraints.
---

### Skill: Valve Comparison Effects

**Purpose**
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

**When to Use**
- When a valve (V1, V2, V3) is opened exactly once, and the comparison between connected tanks (A-B, B-C, C-D) determines the adjustment pattern.

**Inputs / Expected Context**
- Initial tank levels [A, B, C, D] in order.
- Valve action (V1, V2, V3).
- Comparison result (HIGH, EQUAL, LOW) between connected tanks.

**Workflow**
1. **Compare connected tanks** (e.g., A and B for V1).
2. **Apply adjustments** based on comparison:
   - **HIGH (left > right):** Left tank decreases by 1, right tank increases by 1.
   - **EQUAL (left == right):** Both tanks increase by 1.
   - **LOW (left < right):** Left tank increases by 1, right tank decreases by 1.
3. **Simultaneously update all connected tanks** for the valve.
4. **Clamp values** to zero if any tank's level drops below zero.

**Verification**
- Confirm adjustments align with the comparison result.
- Ensure all changes are applied simultaneously.
- Validate zero-bound constraints (no negative levels).

**Constraints / Guardrails**
- Only the specified valve is active; others remain unchanged.
- Adjustments are deterministic per comparison.
- Zero is the minimum allowed level; negative values are set to zero.
- Applies only to the connected tanks of the opened valve.

**Output**
- Updated tank levels [A, B, C, D] after the valve's effect.
