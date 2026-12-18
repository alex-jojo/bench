

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

## Application Procedure
1. **Identify the color** of the key (K1: Blue, K2: Red, K3: Green).  
2. **Determine the position state** of the color cards:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in 1–3, one in 4–6.  
3. **Apply the corresponding rule** for the key and position state.  
4. **Execute the action**, which always costs one action.  
5. **Repeat** until the goal is achieved (reward 1) or the budget is exhausted (reward 0).  

---

## Supported Rules

### **K1 (Blue)**
- **BOTH_LEFT**:  
  - Move both Blue cards to positions 2 and 4.  
    *Example:* B cards at 1 and 3 → moved to 2 and 4 (H01, H02, H10).  
  - *Exception:* In H05, both B cards in positions 1–3 are moved to 2 and 4.  
- **SPLIT**:  
  - Move the **right Blue card** to position 3 (H01, H04, H07).  
    *Example:* B at 3 (left) and 6 (right) → B at 3 (left) remains, B at 6 moves to 3 (H03).  
  - *Alternative:* Swap positions (H05).  
  - *Conflict:* H07 and H05 suggest different behaviors for SPLIT.  
- **BOTH_RIGHT**:  
  - No change (H01, H05).  
  - *Exception:* In H02, both B cards in positions 4–6 are moved to 2 and 4 (conflict with H01).  

### **K2 (Red)**
- **BOTH_LEFT**:  
  - Move the **right Red card** to the right half (position 5).  
    *Example:* R at 1 and 3 → R at 3 (left) and 5 (right) (H05, H10).  
  - *Exception:* In H04, R at 1 and 3 → R at 3 and 5.  
- **SPLIT**:  
  - Move the **left Red card** to position 3 (H04, H07).  
    *Example:* R at 2 (left) and 6 (right) → R at 3 (left) and 6 (right) (H07).  
  - *Alternative:* Swap positions (H05).  
- **BOTH_RIGHT**:  
  - Move both Red cards to positions 4 and 5 (H01, H04).  
    *Example:* R at 5 and 6 → moved to 4 and 5 (H01).  
  - *Exception:* In H04, R at 3 and 5 → moved to 4 and 5 (conflict with H01).  

### **K3 (Green)**
- **BOTH_LEFT**:  
  - Move the **right Green card** to position 6 (H20).  
    *Example:* G at 1 and 2 → G at 2 and 6 (H20).  
  - *Alternative:* Move to position 2 (H01).  
- **BOTH_RIGHT**:  
  - Move the **left Green card** to position 4 (H20).  
    *Example:* G at 5 and 6 → G at 4 and 5 (H20).  
  - *Exception:* In H01, G at 5 and 6 remain unchanged.  
- **SPLIT**:  
  - Move the **right Green card** to position 3 (H04, H07).  
    *Example:* G at 2 (left) and 6 (right) → G at 2 (left) and 3 (right) (H04).  
  - *Conflict:* H05 and H07 show inconsistent behavior (e.g., G at 2 and 5 → G at 3 and 5).  

---

## Unresolved Cases
1. **K1 BOTH_RIGHT**:  
   - H01 and H02 suggest no change, but H02 may have an exception.  
   - H05 shows movement to positions 2 and 4 (conflict).  
2. **K2 SPLIT**:  
   - H05 and H07 suggest swapping, while H04 shows movement to position 3.  
3. **K3 BOTH_LEFT**:  
   - H01 and H20 show conflicting behaviors (no change vs. moving to position 6).  
4. **K3 BOTH_RIGHT**:  
   - H01 and H20 show conflicting behaviors (no change vs. moving to position 4).  
5. **K1 SPLIT**:  
   - H07 and H05 suggest different rules (move to 3 vs. swapping).  

---

## Notes
- **Rules are derived from observed transitions** in trajectories H01–H20.  
- **Conflicts** arise when multiple sources describe different outcomes for the same case.  
- **Unresolved cases** require further data to validate.  
- **Terminal reward (0)** indicates the goal was not achieved within the budget, but individual steps may still follow valid rules.  
- **Actions always cost one action**, even if the queue appears unchanged.  

--- 

This skill provides a comprehensive guide for applying key presses based on observed patterns, while acknowledging uncertainties in untested scenarios.