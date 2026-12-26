

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04

## Application Procedure
1. **Identify the color and case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the current positions of the target color cards.
2. **Apply the corresponding rule** for the selected key (K1, K2, or K3) to rearrange the queue.
3. **Record the action** and update the queue state.
4. **Check for terminal reward** (reward = 1) after each press. If achieved, end the attempt.
5. **Repeat** until the budget is exhausted or the goal is reached.

## Conditional Rules

### **Key K1 (Red, R)**
- **BOTH_LEFT (both R cards in positions 1–3):**
  - **Rule:** Move the left R card to position 2, and the right R card to position 4.  
    *Example:* If R cards are at positions 1 and 3 → positions 2 and 4.  
    *Evidence:* H02, H03, H09, H10, H19.

- **BOTH_RIGHT (both R cards in positions 4–6):**
  - **Rule:** Swap the first and last elements of the queue.  
    *Example:* If R cards are at positions 4 and 6 → swap positions 1 and 6.  
    *Evidence:* H05, H07, H11, H19.

- **SPLIT (one R in left half, one in right):**
  - **Rule:** Move the right R card to position 5.  
    *Example:* If R cards are at positions 3 and 5 → positions 3 and 5 (no change).  
    *Evidence:* H02, H03, H04, H10, H12, H18, H20.  
    *Note:* Conflicts with H09 (moves R to 4) and H15 (swaps non-R cards). Prioritize H02/H03 examples.

---

### **Key K2 (Green, G)**
- **BOTH_LEFT (both G cards in positions 1–3):**
  - **Rule:** Move the right G card to position 4.  
    *Example:* If G cards are at positions 2 and 3 → positions 2 and 4.  
    *Evidence:* H01, H05, H07, H11, H12, H16, H19.

- **BOTH_RIGHT (both G cards in positions 4–6):**
  - **Rule:** Move the left G card to position 1, and the right G card to position 5.  
    *Example:* If G cards are at positions 4 and 6 → positions 1 and 5.  
    *Evidence:* H01, H05, H07, H11, H12, H19.

- **SPLIT (one G in left half, one in right):**
  - **Rule:** Move the right G card to position 5.  
    *Example:* If G cards are at positions 1 and 4 → positions 1 and 5.  
    *Evidence:* H01, H02, H03, H04, H07, H11, H12, H16, H18, H20.  
    *Note:* Conflicts with H09 (moves G to 3) and H15 (swaps non-G cards). Prioritize H01/H02 examples.

---

### **Key K3 (Blue, B)**
- **BOTH_LEFT (both B cards in positions 1–3):**
  - **Rule:** Move the left B card to position 1, and the right B card to the next available position in the left half.  
    *Example:* If B cards are at positions 2 and 3 → positions 1 and 3.  
    *Evidence:* H01, H07, H09, H11, H13, H19.

- **BOTH_RIGHT (both B cards in positions 4–6):**
  - **Rule:** Move the left B card to position 3, and the right B card to position 5.  
    *Example:* If B cards are at positions 4 and 5 → positions 3 and 5.  
    *Evidence:* H05, H11, H12, H19.  
    *Note:* Conflicts with H02 (moves B to 4), H04 (moves B to 4), H16 (moves B to 4). Prioritize H05/H11 examples.

- **SPLIT (one B in left half, one in right):**
  - **Rule:** Move the right B card to position 4.  
    *Example:* If B cards are at positions 1 and 6 → positions 1 and 4.  
    *Evidence:* H02, H04, H08, H16, H18, H20.  
    *Note:* Conflicts with H06 (swaps non-B cards), H15 (moves B to 6). Prioritize H02/H04 examples.

---

## Unresolved Cases
1. **K1 (R) - BOTH_LEFT/BOTH_RIGHT/SPLIT:**  
   - **BOTH_LEFT:** Conflicting rules (H09 suggests moving R to 4, H19 suggests moving R to 2).  
   - **BOTH_RIGHT:** Conflicting rules (H05 swaps first/last, H11 moves R to 1).  
   - **SPLIT:** Conflicting rules (H09 swaps non-R cards, H15 swaps non-R cards).  

2. **K2 (G) - BOTH_LEFT/BOTH_RIGHT:**  
   - **BOTH_LEFT:** Conflicting rules (H05 moves G to 4, H11 moves G to 4).  
   - **BOTH_RIGHT:** Conflicting rules (H01 moves G to 1/5, H11 moves G to 1/5).  

3. **K3 (B) - BOTH_LEFT/BOTH_RIGHT/SPLIT:**  
   - **BOTH_LEFT:** Conflicting rules (H01 moves B to 1/3, H19 moves B to 2/3).  
   - **BOTH_RIGHT:** Conflicting rules (H05 moves B to 3/5, H02 moves B to 4).  
   - **SPLIT:** Conflicting rules (H06 swaps non-B cards, H15 moves B to 6).  

---

## Notes
- **Terminal Reward:** Achieved in H01, H07, H19 (reward = 1), but not in H03, H10 (reward = 0).  
- **Action Cost:** Pressing a key even if the queue remains unchanged costs one action.  
- **Consistency:** The same key and case always use the same rearrangement rule.  
- **Unverified Cases:** Rules for untested scenarios (e.g., K1 split, K2 both-right) remain speculative.  
- **Examples:** Refer to trajectory steps (e.g., H01, H02, H05) for validation of supported rules.  
```