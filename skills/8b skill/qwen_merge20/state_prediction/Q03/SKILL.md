

# Synthesized Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q03

## Application Procedure
1. **Determine the Case**: Before pressing a key, identify the **case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the color associated with the key (G for K1, R for K2, B for K3).  
2. **Apply the Rule**: Use the corresponding rule for the key and case. If the rule is unresolved, prioritize the most frequently observed behavior or note ambiguity.  
3. **Track Changes**: Record the queue state after each action to verify alignment with the goal.

---

## Conditional Rules

### **Key K1 (G)**
- **BOTH_LEFT**:  
  - **Rule**: Shift both G cards right by one position.  
  - **Example**: Positions 1 and 2 → 2 and 3 (H01, H02, H05, H06, H07, H14, H16, H17, H18, H19).  
  - **Unresolved**: No evidence for BOTH_RIGHT or SPLIT in this case.  

- **BOTH_RIGHT**:  
  - **Rule**: Move the left G card to position 3 and the right G card to position 5.  
  - **Example**: Positions 4 and 6 → 3 and 5 (H03, H10, H13).  
  - **Unresolved**: Conflicts with H01 (left G to position 1) and H06 (left G to position 2).  

- **SPLIT**:  
  - **Rule**: Move the left G card to position 1 (H01, H02, H07, H12, H14, H16, H17, H18, H19).  
  - **Alternative Rule**: Move the left G card to position 3 (H03, H04, H05, H10, H13).  
  - **Unresolved**: Conflicts between position 1 and 3; H06 suggests shifting right by one (e.g., 1 → 2).  

---

### **Key K2 (R)**
- **BOTH_LEFT**:  
  - **Rule**: Shift both R cards right by one position.  
  - **Example**: Positions 1 and 2 → 2 and 3 (H01, H02, H05, H06, H07, H14, H16, H17, H18, H19).  
  - **Unresolved**: H04 suggests moving the right R card to position 2 (e.g., 5 and 6 → 5 and 2).  

- **BOTH_RIGHT**:  
  - **Rule**: Move the right R card to position 2, leaving the left R card unchanged.  
  - **Example**: Positions 5 and 6 → 5 and 2 (H02, H04, H09).  
  - **Unresolved**: H06 suggests moving the left R card left by one (e.g., 4 and 5 → 3 and 4).  

- **SPLIT**:  
  - **Rule**: Move the left R card to position 1 (H02, H04, H09, H10, H12, H14, H16, H17, H18, H19).  
  - **Alternative Rule**: Move the left R card to the next position in the left half (e.g., 1 → 2, 2 → 3) (H06, H10, H16).  
  - **Unresolved**: H06’s Step 5 shows inconsistency (left R card moves to position 2 instead of 1).  

---

### **Key K3 (B)**
- **BOTH_LEFT**:  
  - **Rule**: Swap both B cards with the next two positions in the right half (positions 4 and 5).  
  - **Example**: Positions 1 and 2 → 4 and 5 (H03, H17).  
  - **Unresolved**: H04 suggests swapping with the first two positions in the left half (positions 1 and 2).  

- **BOTH_RIGHT**:  
  - **Rule**: Move the left B card to position 2, leaving the right B card unchanged.  
  - **Example**: Positions 5 and 6 → 2 and 6 (H02, H10, H14).  
  - **Alternative Rule**: No change (H09, H10).  
  - **Unresolved**: H17 shows no change in BOTH_RIGHT (positions 5 and 6 → 5 and 6).  

- **SPLIT**:  
  - **Rule**: Move the left B card to position 1 and the right B card to position 4 (H04, H17, H18, H19).  
  - **Alternative Rule**: Move the left B card to position 2 (H06, H10).  
  - **Alternative Rule**: Swap the two B cards (H07, H09, H20).  
  - **Unresolved**: H10 shows no change in some SPLIT cases (e.g., positions 2 and 4 → 2 and 4).  

---

## Unresolved Cases
1. **K1 (G) SPLIT**: Conflicts between moving left G to position 1 vs. 3.  
2. **K2 (R) SPLIT**: Conflicts between moving left R to position 1 vs. next position in the left half.  
3. **K3 (B) BOTH_LEFT**: Conflicts between swapping with left/right halves.  
4. **K3 (B) SPLIT**: Conflicts between swapping, moving to 1/4, or no change.  
5. **K1 (G) BOTH_RIGHT**: No observed case; speculative behavior.  
6. **K2 (R) BOTH_LEFT**: No observed case; speculative behavior.  
7. **K3 (B) BOTH_RIGHT**: Conflicts between moving to position 2 vs. no change.  

---

## Evidence and Notes
- **Confirmed Rules**:  
  - K1 BOTH_LEFT (H01, H02, H05, H06, H07, H14, H16, H17, H18, H19).  
  - K2 BOTH_LEFT (H01, H02, H05, H06, H07, H14, H16, H17, H18, H19).  
  - K3 BOTH_LEFT (H03, H17).  
  - K3 BOTH_RIGHT (H02, H10, H14).  
- **Unresolved**: All other cases lack consistent evidence.  
- **Terminal Reward**: Achieved in some trajectories (e.g., H03, H17) but not others (e.g., H05, H10).  

--- 

This skill synthesizes all observed rules and unresolved cases, prioritizing the most frequently validated behaviors while acknowledging ambiguities. Always verify with the latest trajectory data before applying rules.