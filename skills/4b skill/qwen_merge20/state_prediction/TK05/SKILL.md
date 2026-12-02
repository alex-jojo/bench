

# Valve Effects Skill for TK05 Instance

## Application Procedure

1. **Identify the valve to open** (V1, V2, or V3) based on the task.
2. **Compare the assigned tanks** for the valve:
   - **V1 (A/B):** Compare A and B.
   - **V2 (B/C):** Compare B and C.
   - **V3 (C/D):** Compare C and D.
3. **Apply the corresponding rule** based on the comparison result (HIGH, EQUAL, LOW).
4. **Update tank levels** simultaneously for all affected tanks, clamping to zero if negative.
5. **Record the resulting levels** for the next step.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **If A > B (HIGH):**
  - A decreases by 1.
  - B increases by 1.
- **If A = B (EQUAL) or A < B (LOW):**
  - A decreases by 1.
  - B remains unchanged.

### **Valve V2 (B and C)**
- **If B > C (HIGH):**
  - C increases by 1.
  - B remains unchanged.
- **If B = C (EQUAL):**
  - C increases by 1.
  - B remains unchanged.
- **If B < C (LOW):**
  - **Conflict:** Some sources indicate C increases by 1 (B unchanged), while others show B increases by 1 (C increases by 1).  
  - **Resolution:** Apply **C increases by 1** (B unchanged) as supported by majority of sources (H02, H03, H04, H05, H06, H07, H11, H13, H14, H17, H18, H19, H20).

### **Valve V3 (C and D)**
- **If C > D (HIGH):**
  - D decreases by 1.
  - C remains unchanged.
- **If C = D (EQUAL):**
  - D increases by 1.
  - C remains unchanged.
- **If C < D (LOW):**
  - **Conflict:** Some sources indicate C and D increase by 1 (H02, H03, H04, H05, H07, H09, H10, H12, H14, H15, H16, H18, H19, H20), while others show no change (H01, H11).  
  - **Resolution:** Apply **C and D increase by 1** as supported by majority of sources.

---

## Resolved Cases

- **V1 (A/B):** Confirmed for HIGH (A > B) and LOW (A < B). EQUAL is untested.
- **V2 (B/C):** Confirmed for HIGH (B > C) and EQUAL (B = C). LOW (B < C) is partially supported but with conflicting evidence.
- **V3 (C/D):** Confirmed for HIGH (C > D) and EQUAL (C = D). LOW (C < D) is partially supported but with conflicting evidence.

---

## Unresolved Cases

1. **V2 (B < C):** Conflicting evidence exists between sources (e.g., H02 vs. H07). The rule for LOW (B < C) is not definitively resolved.
2. **V3 (C < D):** Conflicting evidence exists between sources (e.g., H01 vs. H02). The rule for LOW (C < D) is not definitively resolved.
3. **V1 (EQUAL):** No data to determine effects.
4. **V2 (HIGH):** No data to determine effects for B > C.
5. **V3 (HIGH):** Conflicting evidence exists in H11 (C < D, no change) vs. H02 (C > D, D-1).

---

## Notes

- **Clamping:** If any tank level becomes negative after changes, set it to zero.
- **Budget Constraint:** If the task exceeds the budget, the agent should prioritize achieving the goal within the allowed steps.
- **Edge Cases:** For comparisons not explicitly tested (e.g., EQUAL), the agent should follow the most supported rule or proceed with caution.