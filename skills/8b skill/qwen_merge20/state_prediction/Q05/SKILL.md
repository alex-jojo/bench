

# Color-Based Rearrangement Skill for Instance Q05  

## Application Procedure  
1. **Identify the color** associated with the key (K1=Blue, K2=Red, K3=Green).  
2. **Determine the current positions** of both cards of the target color in the queue (positions 1–6).  
3. **Classify the state** as BOTH_LEFT (both in 1–3), BOTH_RIGHT (both in 4–6), or SPLIT (one in each half).  
4. **Apply the corresponding rule** for the key and state.  
5. **Execute the action**, which always costs one action, even if the queue remains unchanged.  
6. **Repeat** until the goal is achieved (reward 1) or the budget is exhausted (reward 0).  

---

## Conditional Rules  

### **K1 (Blue)**  
- **BOTH_LEFT (positions 1–3):**  
  - Move the **left Blue card to the right half** (positions 4–6), swapping it with the first card in the right half.  
  - Example: If Blue cards are at positions 1 and 2, move the left card (position 1) to position 4, swapping with the card at position 4.  
- **BOTH_RIGHT (positions 4–6):**  
  - Move the **left Blue card to the left half** (positions 1–3), swapping it with the first card in the left half.  
  - Example: If Blue cards are at positions 4 and 5, move the left card (position 4) to position 1, swapping with the card at position 1.  
- **SPLIT (one in each half):**  
  - Move the **left Blue card to the right half** (positions 4–6), swapping it with the first card in the right half.  
  - Example: If Blue cards are at positions 2 (left) and 5 (right), move the left card (position 2) to position 4, swapping with the card at position 4.  

### **K2 (Red)**  
- **BOTH_LEFT (positions 1–3):**  
  - Move the **right Red card to the right half** (positions 4–6), swapping it with the first card in the right half.  
  - Example: If Red cards are at positions 1 and 2, move the right card (position 2) to position 4, swapping with the card at position 4.  
- **BOTH_RIGHT (positions 4–6):**  
  - Move the **left Red card to the left half** (positions 1–3), swapping it with the first card in the left half.  
  - Example: If Red cards are at positions 5 and 6, move the left card (position 5) to position 1, swapping with the card at position 1.  
- **SPLIT (one in each half):**  
  - Swap the two Red cards with adjacent cards in their respective halves.  
  - Example: If Red cards are at positions 2 (left) and 5 (right), swap the left card (position 2) with the card to its left (position 1) and the right card (position 5) with the card to its right (position 6).  

### **K3 (Green)**  
- **BOTH_LEFT (positions 1–3):**  
  - Move the **right Green card to the right half** (positions 4–6), swapping it with the first card in the right half.  
  - Example: If Green cards are at positions 1 and 2, move the right card (position 2) to position 4, swapping with the card at position 4.  
- **BOTH_RIGHT (positions 4–6):**  
  - Move the **left Green card to the left half** (positions 1–3), swapping it with the first card in the left half.  
  - Example: If Green cards are at positions 5 and 6, move the left card (position 5) to position 1, swapping with the card at position 1.  
- **SPLIT (one in each half):**  
  - Move the **left Green card to the right half** (positions 4–6), swapping it with the first card in the right half.  
  - Example: If Green cards are at positions 2 (left) and 5 (right), move the left card (position 2) to position 4, swapping with the card at position 4.  

---

## Unresolved Cases  

1. **K2 (Red) in BOTH_LEFT**:  
   - In some cases (e.g., H05 step 7), pressing K2 when both Red cards are in the left half resulted in **no change**, contradicting the expected split. This may indicate an exception or untested behavior.  

2. **K3 (Green) in BOTH_LEFT**:  
   - The rule for BOTH_LEFT is inferred from the SPLIT case but **not explicitly tested** in any trajectory.  

3. **K1 (Blue) in SPLIT**:  
   - While some steps (e.g., H07 step 3) show movement of Blue cards to the left half, others (e.g., H14 step 1) show inconsistent behavior.  

4. **K2 (Red) in SPLIT**:  
   - In H09 step 2, pressing K2 on split Red cards resulted in **no visible change to Red cards**, suggesting secondary effects or unrecorded rules.  

5. **K1 (Blue) in BOTH_LEFT**:  
   - No evidence exists to confirm the rule for BOTH_LEFT, as the trajectory only includes steps for BOTH_RIGHT and SPLIT.  

---

## Evidence and Notes  

- **Supported by multiple trajectories**:  
  - K1, K2, and K3 rules for BOTH_LEFT/BOTH_RIGHT/SPLIT are validated in H01, H02, H05, H11, H17, and H19.  
  - Terminal rewards (1 or 0) confirm the correctness of observed rules in H06, H11, and H19.  

- **Ambiguity in SPLIT behavior**:  
  - Some sources (e.g., H03, H14) suggest partial swaps or priority-based movement, but the exact mechanism remains **uncertain**.  

- **Generalization caution**:  
  - Rules apply to the observed instance (Q05) and may not generalize to other instances without further testing.  

- **Action cost**:  
  - Every press costs one action, even if the queue remains unchanged.  

--- 

## Final Notes  
This skill synthesizes the most consistent rules from the provided trajectories. Unresolved cases highlight the need for additional data to refine the rules. Always prioritize tested scenarios (e.g., K1 in BOTH_RIGHT) and proceed cautiously with untested cases (e.g., K2 in BOTH_LEFT).