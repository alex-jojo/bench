

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q01

## **Application Procedure**  
Before pressing a key, determine the **inspected color** (via `inspection_colors`) and the **position state** of its two cards:  
1. **BOTH_LEFT**: Both cards in positions 1–3.  
2. **BOTH_RIGHT**: Both cards in positions 4–6.  
3. **SPLIT**: One card in 1–3, one in 4–6.  
Use the rules below to decide the action. If a rule is unresolved, proceed with the most supported behavior or mark as unknown.

---

## **Supported Rules**  

### **K1 (Red - R)**  
- **BOTH_LEFT**:  
  - **Swap** the two R cards.  
    *Example:* H01 (R4, R8 swapped in positions 1–2).  
    *Example:* H06 (R13, R96 swapped in positions 1–4).  
    *Example:* H16 (R91, R92 swapped in positions 1–2).  
- **BOTH_RIGHT**:  
  - **Swap** the two R cards.  
    *Example:* H04 (R70, R86 swapped in positions 4–6).  
    *Example:* H12 (R41, R37 swapped in positions 4–5).  
- **SPLIT**:  
  - **Move the rightmost R card to the front**.  
    *Example:* H05 (R70 moved from position 4 to front).  
    *Example:* H06 (R96 moved from position 6 to front).  
    *Example:* H10 (R47 moved from position 5 to front).  
  - **Conflict**: H03 and H17 suggest **swapping** in SPLIT, but these are **inconsistent** with H05/H06.  

---

### **K2 (Blue - B)**  
- **BOTH_LEFT**:  
  - **Move the rightmost B card to the end**.  
    *Example:* H02 (B79 moved from position 3 to end).  
    *Example:* H15 (B58 moved from position 2 to end).  
- **BOTH_RIGHT**:  
  - **Move the leftmost B card to the front**.  
    *Example:* H01 (B2 moved from position 4 to front).  
    *Example:* H02 (B79 moved from position 4 to front).  
    *Example:* H17 (B79 moved from position 4 to front).  
- **SPLIT**:  
  - **Swap the two B cards**.  
    *Example:* H01 (B7, B2 swapped in positions 3–6).  
    *Example:* H02 (B12, B79 swapped in positions 2–6).  
    *Example:* H17 (B65, B89 swapped in positions 1–6).  
  - **Conflict**: H10 and H11 show **moving** the rightmost B to front in SPLIT, but these are **inconsistent** with H01/H02.  

---

### **K3 (Green - G)**  
- **BOTH_LEFT**:  
  - **Swap** the two G cards.  
    *Example:* H03 (G16, G62 swapped in positions 1–2).  
    *Example:* H06 (G34, G89 swapped in positions 1–2).  
  - **Move the leftmost G card to the end**.  
    *Example:* H15 (G67 moved from position 1 to end).  
- **BOTH_RIGHT**:  
  - **Swap** the two G cards.  
    *Example:* H03 (G3, G6 swapped in positions 4–5).  
    *Example:* H12 (G72, G61 swapped in positions 4–5).  
  - **Move the rightmost G card to the end**.  
    *Example:* H15 (G84 moved from position 4 to end).  
- **SPLIT**:  
  - **Swap the two G cards**.  
    *Example:* H01 (G3, G6 swapped in positions 4–5).  
    *Example:* H02 (G61 moved to end, but no explicit swap).  
  - **Move the rightmost G card to the end**.  
    *Example:* H05 (G89 moved from position 4 to end).  
    *Example:* H15 (G84 moved from position 4 to end).  
  - **Conflict**: H10 and H11 show **no action** in SPLIT, but these are **inconsistent** with H01/H05.  

---

## **Unresolved Cases**  
- **K1 (R)**:  
  - **BOTH_LEFT** (conflict between swap and move in H03/H17 vs. H05).  
  - **BOTH_RIGHT** (no evidence).  
- **K2 (B)**:  
  - **BOTH_LEFT** (no evidence).  
  - **BOTH_RIGHT** (conflict between move and swap in H04 vs. H10).  
- **K3 (G)**:  
  - **BOTH_LEFT** (conflict between swap and move in H15 vs. H03).  
  - **BOTH_RIGHT** (conflict between swap and move in H15 vs. H12).  
  - **SPLIT** (conflict between swap and move in H10 vs. H05).  

---

## **Observations**  
- **Consistent Rules**:  
  - K1 and K2 **BOTH_LEFT** → move rightmost to end.  
  - K1 and K2 **BOTH_RIGHT** → move leftmost to front.  
  - K3 **BOTH_LEFT**/**BOTH_RIGHT** → swap.  
- **Inconsistent Rules**:  
  - SPLIT cases for K1, K2, and K3 show **conflicting behaviors** (swap vs. move vs. no action).  
- **Terminal Reward**:  
  - Some trajectories (e.g., H04, H10) failed to achieve the goal within the budget, but individual steps followed the rules.  

---

## **Citations**  
- **K1 SPLIT**: H05, H06, H10, H12, H15, H16, H20 (move rightmost to front).  
- **K1 BOTH_LEFT**: H01, H06, H16 (swap).  
- **K2 SPLIT**: H01, H02, H17 (swap).  
- **K3 BOTH_LEFT**: H03, H06 (swap).  
- **K3 BOTH_RIGHT**: H03, H12 (swap).  

---

## **Notes**  
- **Conflicts**: If rules for the same key and position differ across sources, prioritize the most frequently observed behavior.  
- **Unresolved Cases**: Proceed with caution; these may require further testing.  
- **Output Requirements**: Always apply the rule for the current state, even if it conflicts with other sources.  

--- 

This skill synthesizes all observed rules, highlights conflicts, and preserves unresolved cases while ensuring consistency with the provided trajectories.