

# Skill for Instance Q12: Card Rearrangement Rules

## Application Procedure
1. **Determine the branch** (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the color inspected by the key (K1: B, K2: G, K3: R) based on the positions of the two cards of that color.
2. **Apply the corresponding rule** from the supported rules below.
3. **Avoid untested branches** (marked as unresolved) unless additional data confirms a pattern.

---

## Supported Rules

### **K1 (Inspects B)**
- **BOTH_LEFT** (both B cards in positions 1–3):  
  **Swap positions 2 ↔ 4**.  
  *Evidence:* H01, H03, H04, H07, H10, H13, H15, H17, H20.

- **BOTH_RIGHT** (both B cards in positions 4–6):  
  **Swap positions 3 ↔ 6** (conflicting evidence: H12 and H19 suggest alternative rules, but this is the most widely supported).  
  *Evidence:* H01, H12 (swap 3–4 and 5–6), H19 (move to positions 3 and 4).  
  *Note:* Conflicts exist; prioritize swapping 3 ↔ 6 unless further data confirms otherwise.

- **SPLIT** (one B in 1–3, one in 4–6):  
  **Unresolved**.  
  *Conflicting examples:*  
  - H05/H06: Move right B to front, left B to position 4.  
  - H11: Move left B to 4, right B to 6.  
  - H14/H16/H17: Shift position 5 to front or swap positions 2 ↔ 5.  
  *Recommendation:* Avoid using K1 for SPLIT until additional data confirms a consistent rule.

---

### **K2 (Inspects G)**
- **SPLIT** (one G in 1–3, one in 4–6):  
  **Swap positions 3 ↔ 6**.  
  *Evidence:* H01, H03, H04, H06, H07, H10, H12, H13, H14, H20.  
  *Exceptions:* H08 (move left G to front), H15 (move right G to 3, position 3 to 6).  

- **BOTH_LEFT** (both G in 1–3):  
  **Unresolved**.  
  *Evidence:* H06 (rotate first three positions), H15 (move to front).  

- **BOTH_RIGHT** (both G in 4–6):  
  **Unresolved**.  
  *Evidence:* H06 (shift positions 1–3), H15 (move first G to front).  

---

### **K3 (Inspects R)**
- **BOTH_RIGHT** (both R in 4–6):  
  **Swap positions 1 ↔ 6**.  
  *Evidence:* H03, H04, H07, H10, H13, H15, H17, H20.  
  *Conflicts:* H05/H12/H16/H19 suggest alternative rules (rotate, shift).  

- **SPLIT** (one R in 1–3, one in 4–6):  
  **Unresolved**.  
  *Conflicting examples:*  
  - H07/H10/H12/H13: Swap 4 ↔ 5 or rotate 4–5–6.  
  - H09: Move right R to position 5.  
  - H11: Move left R to 2, right R to 5.  

- **BOTH_LEFT** (both R in 1–3):  
  **Unresolved**.  
  *Evidence:* H05 (rotate left), H12 (rotate left), H13 (swap 1 ↔ 3).  

---

## Unresolved Cases
1. **K1 SPLIT**: No consistent rule (H05, H06, H11, H14, H16, H17, H18 conflict).
2. **K2 BOTH_LEFT/BOTH_RIGHT**: No confirmed rules (H06, H15, H17 suggest different actions).
3. **K3 SPLIT/BOTH_LEFT**: No confirmed rules (H07, H09, H11, H13, H16, H19 conflict).

---

## Notes
- **Prioritize supported rules** for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (BOTH_RIGHT).
- **Avoid assumptions** for unresolved cases (e.g., K1 SPLIT, K2 BOTH_LEFT, K3 SPLIT).
- **Test new cases** systematically to resolve conflicts (e.g., K1 BOTH_RIGHT, K3 SPLIT).