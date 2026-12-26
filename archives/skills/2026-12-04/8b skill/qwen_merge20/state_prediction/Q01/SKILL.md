

# Color-Based Rearrangement Rules for Key Presses (Instance Q01)

## Application Procedure
1. **Identify Card Positions**: Before pressing a key, determine if the two cards of its color are in **BOTH_LEFT** (positions 1–3), **BOTH_RIGHT** (positions 4–6), or **SPLIT** (one in each half).
2. **Apply Corresponding Rule**: Use the rule for the identified case and key (K1: Red, K2: Blue, K3: Green) to rearrange the queue.
3. **Track Progress**: Verify intermediate states to ensure alignment with the goal state (reward 1). If the goal is reached, terminate the attempt. If the budget is exhausted, end with reward 0.

## Conditional Rules

### **K1 (Red)**
- **BOTH_LEFT (positions 1–3):**  
  - **Rule**: Swap the two red cards.  
  - **Evidence**: H03 (step 1), H05 (step 2), H10 (step 2), H16 (step 5), H19 (step 3).  
  - **Exception**: H01 (step 2) and H16 (step 1) suggest moving both cards to the left half, but these are inconsistent with majority evidence.  

- **BOTH_RIGHT (positions 4–6):**  
  - **Rule**: Swap the two red cards.  
  - **Evidence**: H05 (step 2), H19 (step 1), H20 (step 3).  

- **SPLIT (one in each half):**  
  - **Rule**: Swap the two red cards.  
  - **Evidence**: H02 (step 1), H03 (step 2), H05 (step 3), H06 (steps 1–3), H10 (step 2), H12 (step 1), H14 (step 1), H16 (step 4), H19 (step 5), H20 (step 5).  
  - **Conflict**: H01 (step 2) and H16 (step 1) suggest moving both cards to the left half, but these are exceptions and not consistently observed.  

---

### **K2 (Blue)**
- **BOTH_LEFT (positions 1–3):**  
  - **Rule**: Move the **rightmost blue card** to the end of the queue (position 6).  
  - **Evidence**: H01 (step 1), H07 (step 1), H10 (step 3), H13 (step 3), H16 (step 3), H19 (step 3).  

- **BOTH_RIGHT (positions 4–6):**  
  - **Rule**: Move the **leftmost blue card** to the front (position 1).  
  - **Evidence**: H02 (step 3), H05 (step 3), H07 (step 3), H12 (step 1), H13 (step 1), H16 (step 4), H19 (step 4).  

- **SPLIT (one in each half):**  
  - **Rule**: Swap the two blue cards.  
  - **Evidence**: H02 (step 1), H03 (step 2), H05 (step 3), H06 (step 1), H10 (step 3), H12 (step 1), H14 (step 1), H16 (step 6), H19 (step 6), H20 (step 1).  
  - **Conflict**: H07 (step 4) suggests untested behavior for split cases, but majority evidence supports swapping.  

---

### **K3 (Green)**
- **BOTH_LEFT (positions 1–3):**  
  - **Rule**: Move the **rightmost green card** to the end of the queue (position 6).  
  - **Evidence**: H01 (step 1), H03 (step 1), H07 (step 2), H10 (step 1), H13 (step 1), H16 (step 2), H19 (step 2).  

- **BOTH_RIGHT (positions 4–6):**  
  - **Rule**: Swap the two green cards.  
  - **Evidence**: H03 (step 4), H05 (step 4), H12 (step 2), H13 (step 2), H16 (step 5), H19 (step 5), H20 (step 6).  

- **SPLIT (one in each half):**  
  - **Rule**: Move the **rightmost green card** to the end of the queue (position 6).  
  - **Evidence**: H02 (step 4), H03 (step 2), H05 (step 4), H10 (step 1), H12 (step 2), H14 (step 1), H16 (step 2), H19 (step 4), H20 (step 2).  
  - **Conflict**: H03 (step 4) suggests moving both cards to the right half, but this is inconsistent with majority evidence.  

---

## Unresolved Cases
1. **K1 (Red) in BOTH_LEFT**:  
   - **Conflict**: H01 and H16 suggest moving both cards to the left half, but majority evidence supports swapping. This remains unresolved.  

2. **K2 (Blue) in BOTH_LEFT**:  
   - **Conflict**: H07 (step 4) shows untested behavior, but majority evidence supports moving the rightmost card to the end.  

3. **K3 (Green) in BOTH_LEFT**:  
   - **Conflict**: H03 (step 4) suggests moving both cards to the right half, but majority evidence supports moving the rightmost card to the end.  

4. **K2 (Blue) in SPLIT**:  
   - **Conflict**: H07 (step 4) shows untested behavior, but majority evidence supports swapping.  

5. **K3 (Green) in BOTH_RIGHT**:  
   - **Conflict**: H03 (step 4) suggests moving both cards to the right half, but majority evidence supports swapping.  

---

## Notes
- **Consistency**: The same key and case always use the same rearrangement rule (e.g., K2 in BOTH_LEFT always moves the rightmost card to the end).  
- **Unreliable Cases**: Rules for untested scenarios (e.g., K1 in BOTH_LEFT, K2 in SPLIT) may differ and require further validation.  
- **Goal Achievement**: The trajectory achieved the goal (reward 1) using these rules, but the skill applies only to the observed cases in the instance.  

This skill is based on the observed patterns in the trajectory and assumes consistent behavior for the same key and case. Unresolved cases may require additional testing for generalization.