

```markdown
# Key Rearrangement Skill for Q03

## Application Procedure
Before each key press, identify the color of the key (K1: Green, K2: Red, K3: Blue) and determine the positions of the two cards of that color:
- **BOTH_LEFT**: Both cards in positions 1–3.
- **BOTH_RIGHT**: Both cards in positions 4–6.
- **SPLIT**: One card in each half.

Apply the corresponding rule based on the key and case. If the rule is unclear, refer to the unresolved cases below.

---

## Conditional Rules

### **K1 (Green, G)**
- **BOTH_LEFT**: Swap the two Green cards with the first card of the second half (position 4).  
  - Example: [G1, G2, R3, R4, R5, R6] → [G1, G2, R4, R3, R5, R6].  
- **BOTH_RIGHT**: Swap the two Green cards with the first card of the first half (position 1).  
  - Example: [G1, R2, R3, G4, G5, G6] → [G4, R2, R3, G1, G5, G6].  
- **SPLIT**: Move the **left Green card to position 1**, and the **right Green card remains in its position**.  
  - Example: [R1, G2, R3, G4, R5, R6] → [G2, R1, R3, G4, R5, R6].  

---

### **K2 (Red, R)**
- **BOTH_LEFT**: Swap the two Red cards with the first card of the second half (position 4).  
  - Example: [R1, R2, G3, G4, G5, G6] → [R1, R2, G4, G3, G5, G6].  
- **BOTH_RIGHT**: Swap the two Red cards with the first card of the first half (position 1).  
  - Example: [G1, G2, G3, R4, R5, R6] → [R4, G2, G3, G1, R5, R6].  
- **SPLIT**: Move the **left Red card to position 1**, and the **right Red card remains in its position**.  
  - Example: [G1, R2, G3, R4, G5, G6] → [R2, G1, G3, R4, G5, G6].  

---

### **K3 (Blue, B)**
- **BOTH_LEFT**: Swap the two Blue cards with the first card of the second half (position 4).  
  - Example: [B1, B2, R3, R4, R5, R6] → [B1, B2, R4, R3, R5, R6].  
- **BOTH_RIGHT**: No action (queue remains unchanged).  
  - Example: [R1, R2, R3, B4, B5, B6] → [R1, R2, R3, B4, B5, B6].  
- **SPLIT**: Move the **left Blue card to position 2**, and the **right Blue card to position 6**.  
  - Example: [R1, B2, R3, B4, R5, R6] → [R1, B4, R3, B2, R5, R6].  

---

## Unresolved Cases

1. **K3 (B) in SPLIT**:  
   - Some sources suggest moving the left Blue to position 2 and the right to position 6 (e.g., H01, H08, H19).  
   - Others indicate swapping with first two positions (e.g., H14, H15).  
   - **Conclusion**: Further evidence is needed to confirm the exact rule.

2. **K1 (G) in SPLIT**:  
   - Some sources move the left Green to position 1 (e.g., H01, H02, H08, H19).  
   - Others suggest position 3 (e.g., H03, H04, H05, H07, H10, H12).  
   - **Conclusion**: The rule is inconsistent and requires clarification.

3. **K2 (R) in BOTH_LEFT**:  
   - Some sources swap with position 4 (e.g., H01, H02, H03, H05, H07, H10, H12).  
   - Others suggest different swaps (e.g., H14, H15).  
   - **Conclusion**: The rule is not universally consistent.

4. **K3 (B) in BOTH_RIGHT**:  
   - Some sources say no action (e.g., H01, H06, H14).  
   - Others suggest swapping with first card of first half (e.g., H04, H07, H12).  
   - **Conclusion**: The rule is unresolved.

---

## Example Trajectories

### **K2 (R) in BOTH_LEFT (H01)**  
**Before**: [R82, R53, G17, G36, B52, B48]  
**After**: [B48, R82, R53, G17, G36, B52]  

### **K1 (G) in SPLIT (H03)**  
**Before**: [B52, B48, G17, R53, R82, G36]  
**After**: [G17, B48, B52, R53, R82, G36]  

### **K3 (B) in SPLIT (H01)**  
**Before**: [B52, B48, R82, R53, G17, G36]  
**After**: [B52, B48, G17, R53, R82, G36]  

---

## Notes
- **Terminal Reward**: A reward of 1 indicates the goal was reached. A reward of 0 means the goal was not achieved within the budget, but individual steps may still be correct.
- **Unconfirmed Rules**: For unresolved cases, the agent should proceed with the most supported rule but remain cautious of potential inconsistencies.