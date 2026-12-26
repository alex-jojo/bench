

# Key Press Rearrangement Rules for Instance Q02

## Application Procedure
1. **Determine the color** of the pressed key (K1: Blue, K2: Green, K3: Red).
2. **Identify the positions** of the two cards of that color:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
3. **Apply the corresponding rule** based on the key and case. If no rule matches, proceed with the most supported action or mark as unresolved.

---

## Conditional Rules

### **K1 (Blue)**
- **BOTH_LEFT**:
  - **Rule**: Swap the two G cards in positions 2 and 5 (from H01).  
  - **Note**: Conflicts with H03 (moves rightmost to 6), H15 (swaps 2 and 5), and H19 (moves left to right).  
- **BOTH_RIGHT**:
  - **Rule**: Move the leftmost B card to position 1 (H04), or shift both left by one (H20).  
  - **Note**: Conflicts with H14 (moves to 3–4) and H17 (moves left to front).  
- **SPLIT**:
  - **Rule**: Move the leftmost B card to position 1 (H08), or the rightmost B card to the left half (H09).  
  - **Note**: Conflicts with H04 (moves left B to right half) and H17 (moves right B to second half).  

### **K2 (Green)**
- **BOTH_LEFT**:
  - **Rule**: Move both G cards to the front (H14).  
  - **Note**: Conflicts with H02 (swaps within same half) and H03 (moves rightmost to 6).  
- **BOTH_RIGHT**:
  - **Rule**: Move the leftmost G card to position 1 (H04), or both to front (H14).  
  - **Note**: Conflicts with H02 (swaps within same half) and H18 (inconsistent behavior).  
- **SPLIT**:
  - **Rule**: Swap the two G cards in positions 3 and 6 (H01), or move the leftmost G card to the right half (H09).  
  - **Note**: Conflicts with H14 (no change) and H13 (moves right G to end).  

### **K3 (Red)**
- **BOTH_LEFT**:
  - **Rule**: Swap the two R cards in positions 1 and 2 (H14).  
  - **Note**: Conflicts with H02 (swaps within same half) and H19 (moves left R to front).  
- **BOTH_RIGHT**:
  - **Rule**: Move the leftmost R card to position 1 (H04), or both to front (H19).  
  - **Note**: Conflicts with H18 (no change) and H17 (moves left R to front).  
- **SPLIT**:
  - **Rule**: Move the rightmost R card to the left half’s end (H05), or rotate the right half left (H13).  
  - **Note**: Conflicts with H14 (no change) and H18 (inconsistent behavior).  

---

## Unresolved Cases
1. **K1 (Blue) in BOTH_LEFT**: Conflicting rules (swap G cards vs. move rightmost to 6).  
2. **K1 (Blue) in BOTH_RIGHT**: Conflicting rules (shift left by one vs. move to 3–4).  
3. **K2 (Green) in BOTH_RIGHT**: Inconsistent behavior (move to front vs. no change).  
4. **K3 (Red) in BOTH_RIGHT**: Inconsistent behavior (move to front vs. no change).  
5. **K2 (Green) in SPLIT**: Conflicting rules (swap vs. no change).  
6. **K3 (Red) in SPLIT**: Conflicting rules (rotate right half vs. no change).  

---

## Notes
- **Rule Consistency**: The same key and case always use the same rearrangement rule, as observed in the provided trajectories. However, conflicting rules from different sources indicate potential variability or untested scenarios.  
- **Terminal Reward**: The goal is achieved if the queue reaches a recorded target state within the action budget.  
- **Unresolved Cases**: These require further testing or clarification.  

This skill synthesizes the supported rules and unresolved conflicts from the provided sources, guiding the agent to apply the most consistent rules while acknowledging potential exceptions.