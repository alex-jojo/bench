

# Skill for Instance Q11: Key Press Rearrangement Rules

---

## **Application Procedure**

1. **Pre-Press Analysis**  
   - Identify the two cards of the inspected color (R, G, B) based on `inspection_colors`.  
   - Determine their positions (BOTH_LEFT: 1–3, BOTH_RIGHT: 4–6, SPLIT: one in 1–3, one in 4–6).  

2. **Apply Rule Based on Key and Branch**  
   - Use the conditional rules below for the observed branch.  
   - If the branch is untested, avoid assumptions and prioritize further exploration.  

3. **Construct `next_state`**  
   - Rearrange the queue using the specified permutation or action.  

---

## **Conditional Rules**

### **K1 (Red Inspection)**
- **BOTH_RIGHT (R cards in 4–6):**  
  Rearrange using order `[1,5,3,4,2,6]` (e.g., swap positions 2 and 5).  
  *Supported by H01, H05, H14, H18.*  

- **SPLIT (R cards in both halves):**  
  **Rotate the first three positions left once** (positions 1→2→3→1).  
  *Supported by H13, H19.*  

- **BOTH_LEFT (R cards in 1–3):**  
  **Unresolved.**  
  Conflicting evidence:  
  - H14: Swap positions 4 and 5.  
  - H18: Swap positions 4 and 6.  
  *No definitive rule confirmed; further testing required.*  

---

### **K2 (Green Inspection)**
- **BOTH_RIGHT (G cards in 4–6):**  
  **Rotate the entire queue left once** (move first card to end).  
  *Supported by H02, H08, H14.*  

- **SPLIT (G cards in both halves):**  
  **Swap positions 4 and 6.**  
  *Supported by H03, H12, H14, H18.*  

- **BOTH_LEFT (G cards in 1–3):**  
  **Swap positions 1 and 6, and 2 and 5.**  
  *Supported by H14.*  
  *H09 suggests moving the first card to end and shifting Gs right; this rule is unconfirmed.*  

---

### **K3 (Blue Inspection)**
- **BOTH_LEFT (B cards in 1–3):**  
  **Swap positions 1 and 4.**  
  *Supported by H01, H08, H18, H20.*  

- **BOTH_RIGHT (B cards in 4–6):**  
  **Swap positions 3 and 6.**  
  *Supported by H14, H20.*  

- **SPLIT (B cards in both halves):**  
  **Unresolved.**  
  Conflicting evidence:  
  - H14: Swap positions 2 and 3, and 5 and 6.  
  - H17: Move left B to position 6 and right B to position 3.  
  *No definitive rule confirmed; further testing required.*  

---

## **Unresolved Cases**
1. **K1 (Red) - BOTH_LEFT**: Conflicting evidence (swap 4–5 vs. 4–6).  
2. **K2 (Green) - BOTH_LEFT**: Uncertain behavior (swap 1–6, 2–5 vs. shift first card to end).  
3. **K3 (Blue) - SPLIT**: No consensus on exact rearrangement.  
4. **K1 (Red) - SPLIT**: Some sources suggest swapping positions 1 and 3 (H09), but this conflicts with H13/H19’s rotation rule.  

---

## **Cited Trajectories**
- **H01, H05, H14, H18**: Confirm K1/BOTH_RIGHT and K3/BOTH_LEFT.  
- **H02, H08, H14**: Confirm K2/BOTH_RIGHT.  
- **H03, H12, H14, H18**: Confirm K2/SPLIT.  
- **H13, H19**: Confirm K1/SPLIT rotation.  
- **H14, H17, H20**: Highlight conflicts in K3/SPLIT and K1/BOTH_LEFT.  

---

**Note**: Apply rules only when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the current state. Avoid assumptions for untested branches. Use this skill to guide decisions, but prioritize further testing for unresolved cases.