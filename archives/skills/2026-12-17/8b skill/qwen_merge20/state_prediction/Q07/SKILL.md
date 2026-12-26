

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

## Application Procedure  
1. **Identify the color** of the key (K1 = Blue, K2 = Red, K3 = Green).  
2. **Locate both cards** of the target color in the queue (positions 1–6).  
3. **Determine the case**:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in 1–3, one in 4–6.  
4. **Apply the corresponding rule** for the key and case.  
5. **Execute the rearrangement** (costs 1 action, even if no change).  
6. **Repeat** until the goal is achieved (reward = 1) or the budget is exhausted (reward = 0).  

---

## Conditional Rules  

### **K1 (Blue)**  
- **BOTH_LEFT**:  
  - **Rule**: Move both cards to positions 2 and 4 (e.g., H01, H02, H20).  
  - **Example**: Cards at positions 1 and 3 → positions 2 and 4.  
  - **Conflict**: Some sources suggest moving to the right half (H02, H10), but examples like H01 and H20 prioritize position swaps.  

- **BOTH_RIGHT**:  
  - **Rule**: No change (observed in H01, H08, H10).  
  - **Example**: Cards at 5 and 6 remain unchanged.  
  - **Uncertainty**: Could be an exception or a universal rule (H01, H08).  

- **SPLIT**:  
  - **Rule**: Move the right card to position 3 or 4, depending on context (e.g., H01, H04, H07).  
    - **Example 1**: Card at position 4 → position 3 (H01, H04).  
    - **Example 2**: Card at position 5 → position 4 (H04).  
    - **Example 3**: Swap positions 5 and 6 (H14).  
  - **Conflict**: H05 suggests swapping, while H07 specifies moving to position 3.  

---

### **K2 (Red)**  
- **BOTH_LEFT**:  
  - **Rule**: Move the right card to the right half (e.g., H01, H12).  
  - **Example**: Cards at 1 and 2 → card at 2 moves to position 5 (H12).  
  - **Conflict**: H04 suggests swapping, H10 indicates movement to positions 4 and 5.  

- **BOTH_RIGHT**:  
  - **Rule**: Move both cards left by one position (e.g., H01, H04).  
  - **Example**: Cards at 5 and 6 → positions 4 and 5 (H01).  
  - **Conflict**: H10 shows no change in some cases (e.g., step 6).  

- **SPLIT**:  
  - **Rule**: Move the left card to the right half or swap positions (e.g., H01, H04, H10).  
    - **Example 1**: Left card at position 2 → position 3 (H01).  
    - **Example 2**: Swap left card with position 4 (H10).  
    - **Example 3**: Swap left and right cards (H05, H11).  
  - **Conflict**: H09 and H10 show inconsistent behavior (e.g., left card moves to position 2 vs. 4).  

---

### **K3 (Green)**  
- **BOTH_LEFT**:  
  - **Rule**: Move the right card to position 6 (e.g., H20).  
  - **Example**: Cards at 1 and 2 → card at 2 moves to position 6.  
  - **Conflict**: H08 suggests moving to position 2, H10 indicates no change.  

- **BOTH_RIGHT**:  
  - **Rule**: Move the left card to position 4 (e.g., H20).  
  - **Example**: Cards at 5 and 6 → card at 5 moves to position 4.  
  - **Conflict**: H01 and H08 suggest no change in some cases.  

- **SPLIT**:  
  - **Rule**: Move the right card to position 3 or 6 (e.g., H01, H04, H14).  
    - **Example 1**: Card at position 6 → position 3 (H01, H04).  
    - **Example 2**: Swap cards at positions 3 and 6 (H14).  
    - **Example 3**: No change (H09, H10).  
  - **Conflict**: H09 and H10 show inconsistent behavior (e.g., no effect vs. swaps).  

---

## Unresolved Cases  

1. **K1 BOTH_RIGHT**:  
   - Observed as no change in H01, H08, H10. Could be an exception or a universal rule.  

2. **K2 BOTH_LEFT**:  
   - No observed examples. Rules for both cards in the left half are untested.  

3. **K3 BOTH_LEFT/BOTH_RIGHT**:  
   - No examples for both cards in the same half. Rules are speculative.  

4. **K1 SPLIT**:  
   - Conflicting examples (position 3 vs. 4 vs. swaps). Requires further data.  

5. **K2 SPLIT**:  
   - Inconsistent behavior (left card moves to position 2 vs. 4).  

6. **K3 SPLIT**:  
   - Some cases show no effect (H09, H10), while others involve swaps (H14).  

---

## Observations and Notes  

- **Rule Validity**: Rules are derived from observed transitions in trajectories (e.g., H01, H04, H10).  
- **Terminal Reward**: A reward of 0 indicates the goal was not reached within the budget, but individual steps may have been correct.  
- **Caveats**:  
  - A single example cannot establish universal rules.  
  - Alternative explanations (e.g., K1 BOTH_RIGHT being a no-op) are possible.  
  - Conflicts between rules are noted, and further testing is required for unresolved cases.  

--- 

This skill applies to the specific instance Q07 and is based on the observed trajectories. Rules are deterministic for supported cases but may require refinement for untested scenarios.