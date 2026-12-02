

# Synthesized Skill for Instance Q03

## Application Procedure

1. **Before each press**, determine the configuration of the inspected color's cards:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in positions 1–3, one in positions 4–6.

2. **Apply the corresponding rule for the chosen key and configuration** (see **Conditional Rules** below).

3. **If the configuration is untested**, avoid assuming a rule and skip the press (costs 1 action).

---

## Conditional Rules

### **K1 (Green)**
- **BOTH_LEFT**: *Unresolved* (no consistent rule across sources).
- **BOTH_RIGHT**: *Unresolved* (no consistent rule across sources).
- **SPLIT**: **Swap positions 1 and 3**.  
  - *Evidence*: H01, H03, H04, H05, H08, H10, H11, H13, H15, H18, H19, H20.

### **K2 (Red)**
- **BOTH_LEFT**: *Unresolved* (conflicting rules in H03, H05, H13, H20).
- **BOTH_RIGHT**: *Unresolved* (conflicting rules in H02, H13, H14, H15, H20).
- **SPLIT**:  
  - **Option 1**: **Swap the leftmost R card (in positions 1–3) with position 3**.  
    - *Evidence*: H04, H10, H11, H15, H18.
  - **Option 2**: **Rotate the first three positions right by one** (e.g., [A, B, C] → [C, A, B]).  
    - *Evidence*: H16.

  - *Note*: If both options are unconfirmed, **swap positions 1 and 3** (as in H04, H15, H18).

### **K3 (Blue)**
- **BOTH_LEFT**:  
  - **Swap positions 3 and 5**.  
    - *Evidence*: H03, H13, H19.
- **BOTH_RIGHT**: *Unresolved* (conflicting rules in H02, H10, H11, H14, H20).
- **SPLIT**:  
  - **Option 1**: **Rotate the queue left by one** (move first element to end).  
    - *Evidence*: H04, H16, H17.
  - **Option 2**: **Move the left B to position 1 and the right B to position 3**.  
    - *Evidence*: H15, H18.
  - **Option 3**: **Swap positions 2 and 4**.  
    - *Evidence*: H19.

  - *Note*: If multiple options are unconfirmed, **rotate left** (as in H04, H16, H17).

---

## Unresolved Cases

- **K1 (Green)**: Effects for **BOTH_LEFT** and **BOTH_RIGHT** configurations are untested.
- **K2 (Red)**: Effects for **BOTH_LEFT** and **BOTH_RIGHT** are untested; **SPLIT** behavior is ambiguous (multiple conflicting rules).
- **K3 (Blue)**: Effects for **BOTH_RIGHT** are untested; **SPLIT** behavior has multiple conflicting rules (rotation, position swaps, etc.).

---

## Notes

- **Same key and case always use the same rule** (as per problem statement).
- **Failed submissions** (e.g., no progress toward the goal) may indicate an untested or incorrect rule. Re-evaluate such cases with additional evidence.
- **Unconfirmed rules** should be treated as hypotheses until validated by multiple trajectories.

---

**Trajectory Evidence Summary**  
- **K1 (SPLIT)**: Consistently swaps 1 and 3 (H01, H03, H04, H05, H08, H10, H11, H13, H15, H18, H19, H20).  
- **K2 (SPLIT)**: Multiple rules exist (H04, H10, H11, H15, H16, H18).  
- **K3 (SPLIT)**: Multiple rules exist (H04, H15, H16, H17, H18, H19).  

**Final Recommendation**: Use confirmed rules (e.g., K1 SPLIT, K3 BOTH_LEFT) and avoid assumptions for untested configurations.