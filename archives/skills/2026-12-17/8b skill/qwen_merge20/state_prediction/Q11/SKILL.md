

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Q11

## Application Procedure
1. **Identify the color** of the key pressed (K1 = Red, K2 = Green, K3 = Blue).  
2. **Determine the case** of the color cards:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in 1–3, one in 4–6.  
3. **Apply the corresponding rule** based on the key and case.  
4. **Update the queue** using the rule's rearrangement.  

---

## Conditional Rules

### **K1 (Red)**  
- **BOTH_LEFT**: No change.  
- **BOTH_RIGHT**: Move the **leftmost Red card** to position **1** (front), leaving the right Red card unchanged.  
  - *Example*: R at positions 5 and 6 → R5 moves to 1, R6 stays.  
- **SPLIT**: Move the **left Red card** to position **1**, leave the right Red card unchanged.  
  - *Example*: R at positions 2 and 6 → R2 moves to 1, R6 stays.  

---

### **K2 (Green)**  
- **BOTH_LEFT**: Move both Green cards to the **right half** (positions 4–6), preserving their order.  
  - *Example*: G at 1 and 2 → G1 moves to 4, G2 to 5.  
- **BOTH_RIGHT**: Move both Green cards **left by one position** (to positions 3 and 4).  
  - *Example*: G at 4 and 5 → G4 moves to 3, G5 to 4.  
- **SPLIT**: Move the **right Green card** to position **4**, leave the left Green card unchanged.  
  - *Example*: G at 2 and 5 → G5 moves to 4, G2 stays.  

---

### **K3 (Blue)**  
- **BOTH_LEFT**: Move the **left Blue card** to position **4** (right half), leave the right Blue card unchanged.  
  - *Example*: B at 1 and 2 → B1 moves to 4, B2 stays.  
- **BOTH_RIGHT**: Swap the two Blue cards with **R cards in positions 3 and 6**.  
  - *Example*: B at 4 and 5 → B4 swaps with R3, B5 swaps with R6.  
- **SPLIT**: Move the **left Blue card** to position **2**, the **right Blue card** to position **5**.  
  - *Example*: B at 3 and 6 → B3 moves to 2, B6 moves to 5.  

---

## Unresolved Cases

1. **K1 (BOTH_LEFT)**: No observed behavior. Rule is speculative.  
2. **K3 (BOTH_RIGHT)**: Conflicting evidence. Some sources suggest swapping with R cards (H01, H04), others indicate no change (H18).  
3. **K2 (BOTH_LEFT)**: Conflicting rules. Some sources suggest moving to right half (H01), others imply no change (H18).  
4. **K3 (SPLIT)**: Inconsistent movement in step 4 (H03, H06). Rule may vary based on context.  

---

## Notes
- Rules apply **only to the observed cases** in the trajectory.  
- **Unchanged queues** still cost one action.  
- **Terminal reward (1)** confirms rules led to the goal in some trajectories.  
- **Unresolved cases** require further testing for generalization.  

--- 

This skill synthesizes consistent rules from multiple sources while explicitly noting unresolved ambiguities.