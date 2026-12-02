

# **Markdown Skill for Q04: Color-Based Rearrangement Rules**

## **Application Procedure**
1. **Before each press**, determine the position state (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color (R, G, B).  
2. **Apply the corresponding rule** for the key (K1, K2, K3) based on the color and position state.  
3. **Track the queue** after each action to ensure progress toward the goal state.  
4. **Terminate** when the terminal reward (1) is achieved or the budget is exhausted (reward 0).  

---

## **Conditional Rules**

### **K1 (Red, R)**  
- **BOTH_LEFT (positions 1–3):**  
  - **Rule:** Swap the two R cards **within the left half**.  
  - **Example:** If R cards are at positions 1 and 3, swap them to 3 and 1 (e.g., H05, H13).  
  - **Unresolved:** If both R cards are in the left half and the queue remains unchanged (e.g., H16, H17), this may indicate a no-op or an untested edge case.  

- **BOTH_RIGHT (positions 4–6):**  
  - **Rule:** Swap the two R cards **within the right half**.  
  - **Example:** If R cards are at positions 4 and 6, swap them to 6 and 4 (e.g., H05, H13).  
  - **Unresolved:** If the queue remains unchanged (e.g., H16, H17), this may indicate a no-op.  

- **SPLIT (one card in each half):**  
  - **Rule:** Move the **right R card to the left half** (preserving its order relative to other cards).  
  - **Example:** If R cards are at positions 3 (left) and 5 (right), move the right R (position 5) to position 4 (left) (e.g., H04, H15, H19).  
  - **Unresolved:** If the right R card is moved to the right half (e.g., H16), this may indicate a conflicting rule or untested scenario.  

---

### **K2 (Green, G)**  
- **BOTH_LEFT (positions 1–3):**  
  - **Rule:** Swap the two G cards **within the left half**.  
  - **Example:** If G cards are at positions 1 and 3, swap them to 3 and 1 (e.g., H05, H13).  
  - **Unresolved:** If the queue remains unchanged (e.g., H16), this may indicate a no-op.  

- **BOTH_RIGHT (positions 4–6):**  
  - **Rule:** Swap the two G cards **within the right half**.  
  - **Example:** If G cards are at positions 4 and 6, swap them to 6 and 4 (e.g., H05, H13).  
  - **Unresolved:** If the queue remains unchanged (e.g., H16), this may indicate a no-op.  

- **SPLIT (one card in each half):**  
  - **Rule:** Move the **right G card to the left half** (preserving its order relative to other cards).  
  - **Example:** If G cards are at positions 2 (left) and 5 (right), move the right G (position 5) to position 3 (left) (e.g., H01, H02, H04, H15, H19).  
  - **Unresolved:** If the right G card is moved to the right half (e.g., H10), this may indicate a conflicting rule or untested scenario.  

---

### **K3 (Blue, B)**  
- **BOTH_LEFT (positions 1–3):**  
  - **Rule:** Swap the two B cards **within the left half**.  
  - **Example:** If B cards are at positions 1 and 2, swap them to 2 and 1 (e.g., H01, H05).  
  - **Unresolved:** If the queue remains unchanged (e.g., H16), this may indicate a no-op.  

- **BOTH_RIGHT (positions 4–6):**  
  - **Rule:** Swap the two B cards **within the right half**.  
  - **Example:** If B cards are at positions 4 and 6, swap them to 6 and 4 (e.g., H05, H13).  
  - **Unresolved:** If the queue remains unchanged (e.g., H16), this may indicate a no-op.  

- **SPLIT (one card in each half):**  
  - **Rule:** Move the **right B card to the left half** (preserving its order relative to other cards).  
  - **Example:** If B cards are at positions 2 (left) and 5 (right), move the right B (position 5) to position 3 (left) (e.g., H01, H02, H04, H15, H19).  
  - **Unresolved:** If the right B card is moved to the right half (e.g., H10), this may indicate a conflicting rule or untested scenario.  

---

## **Unresolved Cases**  
1. **K1 (R) in BOTH_LEFT/BOTH_RIGHT:**  
   - Conflicting evidence exists (e.g., H16, H17 show no change, while H05, H13 show swaps).  
   - **Action:** Assume swaps unless observed otherwise.  

2. **K2 (G) in BOTH_RIGHT:**  
   - H10 suggests moving both G cards to the right half, conflicting with H01–H19’s SPLIT rules.  
   - **Action:** Apply SPLIT rules unless explicitly tested.  

3. **K3 (B) in BOTH_LEFT/BOTH_RIGHT:**  
   - H10 shows no change in SPLIT, conflicting with H01–H19’s SPLIT rules.  
   - **Action:** Apply SPLIT rules unless explicitly tested.  

4. **K1 (R) in SPLIT:**  
   - H16 and H17 show right R card moved to the right half, conflicting with H04, H15, H19.  
   - **Action:** Prioritize H04, H15, H19 unless evidence contradicts.  

---

## **Notes**  
- **Terminal Reward (1):** Confirms the sequence of actions achieved the goal state.  
- **Unchanged Queue:** A press may leave the queue unchanged (costs 1 action) if the rule does not apply or if the queue is already optimal.  
- **Generalization:** Rules apply to the observed cases in the trajectory. Unresolved cases require further validation.  

--- 

This skill synthesizes the most consistent rules across all sources while acknowledging unresolved ambiguities. Always prioritize rules validated by multiple trajectories (e.g., H01, H02, H04, H15, H19) and treat conflicting evidence as untested scenarios.