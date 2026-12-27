

```markdown
# Key Press Rearrangement Rules for Q06 Instance

## Application Procedure
Before each key press, determine the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards of the inspected color. Apply the corresponding rule for the chosen key (K1: Green, K2: Blue, K3: Red). If a rule table is provided, use `rules[action][branch]` to determine the action. The same key and branch always use the same rearrangement rule.

## Conditional Rules

### **K1 (Green)**
- **BOTH_LEFT**:  
  - Move the right Green card to the end of the right half (positions 4–6).  
  - **Example**: If Green cards are in positions 2 and 3, move the right card to position 6.  
  - **Supported by**: H04, H06, H10, H13, H16, H17, H19.  

- **BOTH_RIGHT**:  
  - Swap the two Green cards with the first two cards in the queue.  
  - **Example**: If Green cards are in positions 5 and 6, swap them with positions 1 and 2.  
  - **Supported by**: H03, H04, H13.  

- **SPLIT**:  
  - Move the right Green card to the left half (positions 1–3).  
  - **Example**: If Green cards are in positions 2 and 6, move the right card to position 4.  
  - **Supported by**: H01, H02, H04, H06, H10, H13, H16, H17, H19.  
  - **Exception**: H13 notes a rotation of the first three cards in SPLIT cases (e.g., [A, B, C] → [C, A, B]).  

### **K2 (Blue)**
- **BOTH_LEFT**:  
  - Move the two Blue cards to the right half (positions 4–6).  
  - **Example**: If Blue cards are in positions 1 and 2, move them to positions 4 and 5.  
  - **Supported by**: H01, H02, H04, H06, H10, H13, H16, H17, H19.  

- **BOTH_RIGHT**:  
  - Swap the two Blue cards with the first two cards in the queue.  
  - **Example**: If Blue cards are in positions 5 and 6, swap them with positions 1 and 2.  
  - **Supported by**: H03, H04, H13.  

- **SPLIT**:  
  - Move the left Blue card to the right half (positions 4–6).  
  - **Example**: If Blue cards are in positions 1 and 5, move the left card to position 4.  
  - **Supported by**: H01, H02, H04, H06, H10, H13, H16, H17, H19.  
  - **Exception**: H02 notes that SPLIT swaps Blue cards with Green cards in the right half (e.g., [B, G] → [G, B]).  

### **K3 (Red)**
- **BOTH_LEFT**:  
  - Move the two Red cards to the right half (positions 4–6).  
  - **Example**: If Red cards are in positions 1 and 2, move them to positions 4 and 5.  
  - **Supported by**: H01, H04, H06, H10, H13, H16, H17, H19.  

- **BOTH_RIGHT**:  
  - Swap the two Red cards with the first two cards in the queue.  
  - **Example**: If Red cards are in positions 5 and 6, swap them with positions 1 and 2.  
  - **Supported by**: H03, H04, H13.  

- **SPLIT**:  
  - Move the right Red card to the end of the queue (position 6).  
  - **Example**: If Red cards are in positions 3 and 6, move the right card to position 6.  
  - **Supported by**: H01, H02, H04, H06, H10, H13, H16, H17, H19.  
  - **Exception**: H19 notes that SPLIT may leave the queue unchanged (e.g., if Red cards are in positions 4 and 6).  

---

## Unresolved Cases
1. **K1 (Green)**:  
   - **BOTH_LEFT**: Conflicting rules between "move right to end" (H04, H06) and "swap with first two" (H10).  
   - **SPLIT**: H13 reports a rotation of the first three cards, which is not consistent with other sources.  

2. **K3 (Red)**:  
   - **SPLIT**: H19 reports that the queue may remain unchanged, contradicting the general rule of moving the right card to position 6.  

3. **K2 (Blue)**:  
   - **SPLIT**: H02 notes that swapping Blue cards with Green cards in the right half may occur, which is not explicitly covered in other sources.  

4. **BOTH_LEFT/BOTH_RIGHT**:  
   - For K1, K2, and K3, the behavior when both cards are in the same half (e.g., positions 1–3 or 4–6) is not fully tested in the provided trajectories.  

---

## Notes
- **Terminal Reward**: Achieving the goal state (e.g., ["G5","B51","B53","R17","G4","R26"]) is confirmed in some trajectories (e.g., H03, H16), but not all.  
- **Unverified Possibilities**: Rules for **BOTH_LEFT**/**BOTH_RIGHT** in all cases (e.g., K1 in BOTH_RIGHT) require further validation.  
- **Generalization**: Concrete details (e.g., specific card IDs, positions) should be preserved, while generalizing patterns that apply universally.  

This skill synthesizes the most supported rules from the provided trajectories, while acknowledging unresolved cases that require additional testing.  
```