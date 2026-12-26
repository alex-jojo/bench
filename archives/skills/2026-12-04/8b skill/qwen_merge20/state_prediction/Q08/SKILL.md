

```markdown
# Standalone Skill for Instance Q08: Card Rearrangement Rules

## Application Procedure
1. **Determine the Case**: Before each press, identify the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the color assigned to the key (K1: G, K2: R, K3: B).  
2. **Apply the Rule**: Use the corresponding rule for the key and case. If the case is untested or conflicting, proceed with the most consistent rule or note the uncertainty.  
3. **Cost of Action**: A press that leaves the queue unchanged still costs one action.  

---

## Conditional Rules

### K1 (Green)  
- **BOTH_LEFT**:  
  - Move the **rightmost G card to the end (position 6)**.  
  - *Evidence*: H09, H10, H17, H18.  
- **BOTH_RIGHT**:  
  - Move the **leftmost G card to the front (position 1)**.  
  - *Evidence*: H01, H04, H08.  
- **SPLIT**:  
  - Move the **left G card to the front (position 1)** and the **right G card to position 3**.  
  - *Evidence*: H19, H20.  
  - *Conflict*: Some sources suggest moving both G cards to the left half (H07, H15, H16, H17) or swapping positions (H11).  

---

### K2 (Red)  
- **BOTH_LEFT**:  
  - Shift both R cards **right by one position**.  
  - *Evidence*: H17, H19.  
  - *Conflict*: Other sources suggest swapping with middle positions (H04), moving to positions 2 and 4 (H10), or shifting left (H05).  
- **BOTH_RIGHT**:  
  - Move the **leftmost R card to the left half (position 3)**.  
  - *Evidence*: H05.  
  - *Conflict*: Other sources suggest swapping with middle positions (H04) or moving to positions 3 and 4 (H10).  
- **SPLIT**:  
  - Move both R cards to the **left half**.  
  - *Evidence*: H07, H15, H16, H17.  
  - *Conflict*: Some sources suggest moving to the right half (H20) or swapping positions (H11).  

---

### K3 (Blue)  
- **BOTH_LEFT**:  
  - Move the **rightmost B card to the right half (position 4–6)**.  
  - *Evidence*: H02, H13.  
  - *Conflict*: Other sources suggest swapping positions (H18), moving to the end (H09, H10), or no change (H19).  
- **BOTH_RIGHT**:  
  - Move the **rightmost B card to the front (position 1)**.  
  - *Evidence*: H02, H13.  
  - *Conflict*: Some sources suggest rotating the first three cards (H14) or no change (H19).  
- **SPLIT**:  
  - Move both B cards to the **left half**.  
  - *Evidence*: H07, H15, H16, H17.  
  - *Conflict*: Some sources suggest moving to the right half (H06, H13), swapping positions (H11), or moving left B to front and right B to position 4 (H20).  

---

## Unresolved Cases

### K1 (G)  
- **SPLIT**: Conflicting rules exist for moving both G cards to the left half, swapping positions, or specific placements (e.g., position 3).  

### K2 (R)  
- **BOTH_LEFT**: Conflicting rules for shifting right, swapping with middle positions, or moving to specific positions (e.g., 2 and 4).  
- **BOTH_RIGHT**: Conflicting rules for shifting left, swapping with middle positions, or moving to specific positions (e.g., 3 and 4).  
- **SPLIT**: Conflicting rules for moving to the left/right half or swapping positions.  

### K3 (B)  
- **BOTH_LEFT**: Conflicting rules for moving to the right half, swapping positions, or no change.  
- **BOTH_RIGHT**: Conflicting rules for moving to the front, rotating the first three cards, or no change.  
- **SPLIT**: Conflicting rules for moving to the left/right half, swapping positions, or specific placements (e.g., position 4).  

---

## Notes  
- **Terminal Reward**: The goal is achieved if the queue matches the target within the budget (reward 1).  
- **Unrecorded Transitions**: Failed episodes (e.g., H02, H14) may involve indirect effects or untested rules.  
- **Consistency**: The same key and case always use the same rearrangement rule, as per the problem constraints.  

``` 

This skill synthesizes all observed rules, highlights conflicts, and notes unresolved cases while adhering to the constraints of the instance.