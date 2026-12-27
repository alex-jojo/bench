

# Skill: Queue Rearrangement for Instance Q04

## Application Procedure

1. **Identify Key and Color**:  
   - **K1** inspects **Red (R)**.  
   - **K2** inspects **Green (G)**.  
   - **K3** inspects **Blue (B)**.  

2. **Determine Card Positions**:  
   Before each key press, locate the two cards of the inspected color in the current queue (positions 1–6).  

3. **Classify Branch**:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in each half (1–3 and 4–6).  

4. **Apply Rule**:  
   Use the corresponding rule for the key and branch. If a rule is uncertain, proceed with the most supported action but note the ambiguity.  

---

## Conditional Rules

### **K1 (Red, R)**  
- **BOTH_LEFT**: Swap the two R cards in positions 1–3.  
  - *Example*: `["R59", "B54", "B18", ...]` → `["B18", "R59", "B54", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest no change).  

- **BOTH_RIGHT**: Swap the two R cards in positions 4–6.  
  - *Example*: `["B54", "B18", "R59", "R18", ...]` → `["B54", "B18", "R18", "R59", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest moving cards to front/end).  

- **SPLIT**: Move the **right R card to the left half** (positions 1–3), and the **left R card to the right half** (positions 4–6).  
  - *Example*: `["B54", "R59", "B18", "R18", ...]` → `["B54", "R18", "B18", "R59", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest other actions).  

---

### **K2 (Green, G)**  
- **BOTH_LEFT**: Swap the two G cards in positions 1–3.  
  - *Example*: `["G93", "G23", "B54", ...]` → `["G23", "G93", "B54", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest no change).  

- **BOTH_RIGHT**: Move the **right G card to the front** (position 1) and the **left G card to the end** (position 6).  
  - *Example*: `["B54", "B18", "R59", "G23", ...]` → `["G93", "B54", "B18", "R59", "G23", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest swapping).  

- **SPLIT**: Move the **right G card to the front** (position 1) and the **left G card to the end** (position 6).  
  - *Example*: `["B54", "G23", "R59", "G93", ...]` → `["G93", "B54", "R59", "G23", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest other actions).  

---

### **K3 (Blue, B)**  
- **BOTH_LEFT**: Swap the two B cards in positions 1–3.  
  - *Example*: `["B18", "B54", "R59", ...]` → `["B54", "B18", "R59", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest no change).  

- **BOTH_RIGHT**: Swap the two B cards in positions 4–6.  
  - *Example*: `["R59", "B54", "B18", "B93", ...]` → `["R59", "B93", "B18", "B54", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest no change).  

- **SPLIT**: Move the **right B card to the left half** (positions 1–3).  
  - *Example*: `["R59", "B54", "G23", "B93", ...]` → `["B93", "R59", "G23", "B54", ...]`  
  - **Note**: Conflicting evidence exists (some sources suggest no change).  

---

## Unresolved Cases

1. **K1 (R) in BOTH_LEFT**:  
   - Conflicting rules: Some sources suggest swapping, others no change.  

2. **K1 (R) in BOTH_RIGHT**:  
   - Conflicting rules: Some suggest swapping, others moving cards to front/end.  

3. **K1 (R) in SPLIT**:  
   - Conflicting rules: Some suggest moving right card to left half, others swapping with other cards.  

4. **K2 (G) in BOTH_LEFT**:  
   - Conflicting rules: Some suggest swapping, others no change.  

5. **K2 (G) in BOTH_RIGHT**:  
   - Conflicting rules: Some suggest moving right card to front, others swapping.  

6. **K2 (G) in SPLIT**:  
   - Conflicting rules: Some suggest moving right card to front, others swapping.  

7. **K3 (B) in BOTH_LEFT**:  
   - Conflicting rules: Some suggest swapping, others no change.  

8. **K3 (B) in BOTH_RIGHT**:  
   - Conflicting rules: Some suggest swapping, others no change.  

9. **K3 (B) in SPLIT**:  
   - Conflicting rules: Some suggest moving right card to left half, others no change.  

10. **K2 (G) in BOTH_LEFT/SPLIT**:  
    - No evidence in trajectories for these cases.  

11. **K1 (R) in BOTH_LEFT/SPLIT**:  
    - No evidence in trajectories for these cases.  

12. **K3 (B) in BOTH_RIGHT/SPLIT**:  
    - No evidence in trajectories for these cases.  

---

## Notes

- **Failed Submissions**: If a rule leads to a failed submission, it is evidence against that outcome for the observed case.  
- **Generalization**: Rules specific to one episode should be generalized, while edge cases (e.g., untested branches) remain unresolved.  
- **Ambiguity**: Conflicting rules are noted, and the agent should proceed with the most supported action but remain cautious in ambiguous cases.