

# Rearrangement Rules for Keys K1, K2, K3 in Instance Q04

## Application Procedure
1. **Identify Color Positions**: Before pressing a key, determine the positions of the color cards (e.g., Red for K1, Green for K2, Blue for K3).
2. **Determine Case**: 
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
3. **Apply Rule**: Use the corresponding rule for the key and case. Pressing the key even if no change occurs costs an action.
4. **Check for Target**: If the queue matches the target state, the attempt ends with reward 1. If the budget is exhausted, reward is 0.

---

## Conditional Rules

### **K1 (Red)**
- **BOTH_LEFT**:  
  - **Rule**: Move the left card to position 6, the right card to position 4.  
  - **Example**: If R cards are at positions 1 and 3 → after pressing K1, they move to 6 and 4.  
  - **Evidence**: H09, H02, H18.

- **BOTH_RIGHT**:  
  - **Rule**: Swap the first and last cards in the queue.  
  - **Example**: If R cards are at positions 4 and 6 → pressing K1 swaps positions 1 and 6.  
  - **Evidence**: H05, H07, H19.

- **SPLIT**:  
  - **Rule**: Move the right card to position 4.  
  - **Example**: If R cards are at positions 2 and 5 → pressing K1 moves the right card (position 5) to 4.  
  - **Evidence**: H02, H04, H18.

---

### **K2 (Green)**
- **BOTH_LEFT**:  
  - **Rule**: Swap positions 2 and 4.  
  - **Example**: If G cards are at positions 1 and 2 → pressing K2 swaps them to positions 2 and 4.  
  - **Evidence**: H05, H07, H11.

- **BOTH_RIGHT**:  
  - **Rule**: Move the left card to position 1, the right card to position 5.  
  - **Example**: If G cards are at positions 5 and 6 → pressing K2 moves them to 1 and 5.  
  - **Evidence**: H01, H02, H12.

- **SPLIT**:  
  - **Rule**: Move the right card to position 3.  
  - **Example**: If G cards are at positions 1 and 4 → pressing K2 moves the right card to 3.  
  - **Evidence**: H03, H04, H09, H19.

---

### **K3 (Blue)**
- **BOTH_LEFT**:  
  - **Rule**: Move the left card to position 1, the right card to position 3.  
  - **Example**: If B cards are at positions 1 and 2 → pressing K3 moves them to 1 and 3.  
  - **Evidence**: H01, H07, H09.

- **BOTH_RIGHT**:  
  - **Rule**: Move the left card to position 3, the right card to position 5.  
  - **Example**: If B cards are at positions 4 and 5 → pressing K3 moves them to 3 and 5.  
  - **Evidence**: H05, H11, H19.

- **SPLIT**:  
  - **Rule**: Move the right card to position 4.  
  - **Example**: If B cards are at positions 1 and 5 → pressing K3 moves the right card to 4.  
  - **Evidence**: H02, H04, H06, H18.

---

## Unresolved Cases
- **K1 (Red)**:
  - **BOTH_LEFT**: Conflicting rules exist (e.g., H02 suggests moving to 2 and 4, H09 suggests 6 and 4). Further testing is required.
  - **SPLIT**: Some sources suggest moving to 4, others to 3. Clarification needed.

- **K2 (Green)**:
  - **BOTH_LEFT**: Conflicting rules (e.g., H05 suggests swapping 2 and 4, H07 suggests moving to 4). Further testing is required.
  - **BOTH_RIGHT**: Some sources suggest moving to 1 and 5, others to 1 and 6. Clarification needed.

- **K3 (Blue)**:
  - **BOTH_LEFT**: Conflicting rules (e.g., H01 suggests moving to 1 and 3, H07 suggests swapping 1 and 2). Further testing is required.
  - **SPLIT**: Some sources suggest moving to 4, others to 5 or 6. Clarification needed.

---

## Notes
- Rules are derived from observed transitions in the trajectory and may not generalize to all scenarios.
- Pressing a key even when the queue remains unchanged costs an action.
- Some rules may have exceptions or alternate explanations not covered here.