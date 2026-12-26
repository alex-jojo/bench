

# Skill for Instance Q07

## Application Procedure

1. **Identify the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the chosen key based on the positions of the two cards of the inspected color:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **SPLIT**: One card in 1–3, one in 4–6.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.

2. **Apply the corresponding rearrangement rule** for the key and branch:
   - Use the source positions specified in the rule to construct the next state.
   - If a rule is **unresolved**, avoid assumptions and treat the case as untested.

3. **Handle unresolved cases**:
   - For **K1 (B)**: Rules for **BOTH_LEFT** and **BOTH_RIGHT** are unresolved. Use the most supported rule for **SPLIT**.
   - For **K2 (R)**: Rules for **BOTH_LEFT** and **BOTH_RIGHT** are unresolved. Use the most supported rule for **SPLIT**.
   - For **K3 (G)**: Rule for **BOTH_RIGHT** is unresolved. Use the supported rule for **SPLIT** and **BOTH_LEFT**.

---

## Conditional Rules

### **K1 (B) - Blue Inspection**
- **SPLIT** (one B in 1–3, one in 4–6):  
  Rearrange using `[1, 2, 4, 5, 6, 3]` (positions: 1→1, 2→2, 4→3, 5→4, 6→5, 3→6).  
  *Supported by H01, H05, H16.*

- **BOTH_LEFT** (both B in 1–3):  
  Rearrange using `[4, 1, 2, 3, 5, 6]` (positions: 4→1, 1→2, 2→3, 3→4, 5→5, 6→6).  
  *Supported by H01, H02, H09.*  
  **Unresolved**: Rule may vary (e.g., H12, H15 suggest different permutations).

- **BOTH_RIGHT** (both B in 4–6):  
  Rearrange using `[1, 4, 3, 2, 5, 6]` (positions: 1→1, 4→2, 3→3, 2→4, 5→5, 6→6).  
  *Supported by H01, H09.*  
  **Unresolved**: Limited evidence (H12, H18 suggest different swaps).

---

### **K2 (R) - Red Inspection**
- **SPLIT** (one R in 1–3, one in 4–6):  
  Rearrange using `[5, 1, 2, 3, 4, 6]` (positions: 5→1, 1→2, 2→3, 3→4, 4→5, 6→6).  
  *Supported by H01, H05, H11, H16.*

- **BOTH_LEFT** (both R in 1–3):  
  Rearrange using `[5, 2, 3, 4, 1, 6]` (positions: 5→1, 2→2, 3→3, 4→4, 1→5, 6→6).  
  *Supported by H01, H05, H11.*  
  **Unresolved**: Limited evidence (H15, H17 suggest different permutations).

- **BOTH_RIGHT** (both R in 4–6):  
  Rearrange using `[1, 3, 4, 5, 6, 2]` (positions: 1→1, 3→2, 4→3, 5→4, 6→5, 2→6).  
  *Supported by H01, H05.*  
  **Unresolved**: Limited evidence (H04, H07, H19 suggest different swaps).

---

### **K3 (G) - Green Inspection**
- **SPLIT** (one G in 1–3, one in 4–6):  
  Rearrange using `[1, 2, 6, 4, 5, 3]` (positions: 1→1, 2→2, 6→3, 4→4, 5→5, 3→6).  
  *Supported by H01, H02, H03, H04, H06, H07, H09, H17, H18, H19, H20.*

- **BOTH_LEFT** (both G in 1–3):  
  Rearrange using `[2, 3, 4, 5, 6, 1]` (positions: 2→1, 3→2, 4→3, 5→4, 6→5, 1→6).  
  *Supported by H05, H17, H19.*  
  **Unresolved**: Limited evidence (H03 suggests different swaps).

- **BOTH_RIGHT** (both G in 4–6):  
  **Unresolved**: No consistent rule identified.  
  *Note: H01 observed no change in one case, but this may not generalize.*

---

## Unresolved Cases

- **K1 (B)**:  
  - **BOTH_LEFT** and **BOTH_RIGHT** rules are unresolved due to conflicting observations.
- **K2 (R)**:  
  - **BOTH_LEFT** and **BOTH_RIGHT** rules are unresolved due to limited evidence.
- **K3 (G)**:  
  - **BOTH_RIGHT** rule is unresolved. No consistent behavior observed across sources.

---

## Notes

- **Conflicts**: Multiple sources provide conflicting rules for the same key and branch. The most supported rules are listed above, but unresolved cases should be prioritized for further testing.
- **Unresolved Cases**: Treat as untested and avoid assumptions. For example, **K3 (G) - BOTH_RIGHT** may require additional data to confirm a pattern.
- **Terminal Reward**: Reaching the recorded target ends the attempt with reward 1. Use the rules to guide toward this goal.