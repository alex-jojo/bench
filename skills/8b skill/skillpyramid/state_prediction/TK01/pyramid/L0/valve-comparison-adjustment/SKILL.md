---
name: valve-comparison-adjustment
description: |
  Adjusts tank levels based on pairwise comparisons between connected tanks using predefined rules for LOW, EQUAL, and HIGH comparisons.
---

### Skill: Valve Comparison Adjustment

**Purpose**  
Standardize tank level adjustments based on comparisons between connected tanks for any valve.

**When to Use**  
When a valve is opened, compare its connected tanks (left and right) before the action. Apply adjustments based on the comparison type (LOW, EQUAL, HIGH).

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  

**Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Apply adjustments** based on the comparison:  
   - **LOW (left < right):** Decrease left tank by 1, increase right tank by 1.  
   - **EQUAL (left == right):** Increase right tank by 1.  
   - **HIGH (left > right):** Increase left tank by 1.  
3. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
