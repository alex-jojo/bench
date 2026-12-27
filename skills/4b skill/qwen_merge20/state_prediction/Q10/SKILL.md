

```markdown
# Rearrangement Skill for Keys K1, K2, K3

## Application Procedure

Before each press, determine the color assigned to the key (K1: G, K2: B, K3: R). For each key, identify the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards of the color. Apply the corresponding rule for that key and branch. If the rule is not explicitly defined, follow the most common observed behavior or note it as unresolved.

---

## Supported Rules

### **K1 (Green, G)**
- **BOTH_RIGHT**:  
  - **Rule**: Swap the two G cards.  
  - **Evidence**: H01, H06, H10, H13, H15, H17, H20.  
- **SPLIT**:  
  - **Rule**: Move the left G card to the front (position 1 or 2), and the right G card to the back (position 6).  
  - **Evidence**: H02, H06, H07, H08, H10, H16, H19.  
- **BOTH_LEFT**:  
  - **Rule**: No clear consensus. Some sources suggest moving both to the right half (H05, H12), others suggest no change (H09, H15).  
  - **Unresolved**: Conflicting evidence from H02 (move to front), H05 (move to front), H12 (move to right), and H17 (no change).  

---

### **K2 (Blue, B)**
- **SPLIT**:  
  - **Rule**: Swap the two B cards between halves. Move the left B to the left half, and the right B to the right half.  
  - **Evidence**: H01, H04, H07, H08, H10, H11, H13, H14, H16, H18, H19, H20.  
- **BOTH_LEFT**:  
  - **Rule**: No clear consensus. Some sources suggest moving the right B to the end (H03, H05, H12), others suggest no change (H09, H17).  
  - **Unresolved**: Conflicting evidence from H03 (move to end), H05 (move to front), H12 (move to right), and H17 (no change).  
- **BOTH_RIGHT**:  
  - **Rule**: No change (cards remain in their positions).  
  - **Evidence**: H02, H07, H09, H12, H14, H17, H19.  

---

### **K3 (Red, R)**
- **SPLIT**:  
  - **Rule**: Swap the two R cards between halves. Move the left R to the right half, and the right R to the left half.  
  - **Evidence**: H01, H04, H07, H08, H10, H11, H13, H14, H16, H18, H19, H20.  
- **BOTH_LEFT**:  
  - **Rule**: No clear consensus. Some sources suggest swapping (H01, H11), others suggest moving both to the right half (H05, H12), or no change (H17).  
  - **Unresolved**: Conflicting evidence from H01 (swap), H05 (move to front), H12 (move to right), and H17 (no change).  
- **BOTH_RIGHT**:  
  - **Rule**: No change (cards remain in their positions).  
  - **Evidence**: H01, H03, H08, H13, H14, H20.  

---

## Unresolved Cases

### **K1 (G)**
- **BOTH_LEFT**: Conflicting rules: move to front (H02, H05), move to right (H12), no change (H17).  
- **SPLIT**: Some sources suggest no change (H15), others suggest moving left to front (H02, H16).  

### **K2 (B)**
- **BOTH_LEFT**: Conflicting rules: move right to end (H03, H05), move left to front (H09), no change (H17).  
- **BOTH_RIGHT**: Some sources suggest moving left to front (H02, H07), others suggest no change (H09, H12).  

### **K3 (R)**
- **BOTH_LEFT**: Conflicting rules: swap (H01, H11), move to right (H05, H12), no change (H17).  
- **BOTH_RIGHT**: Some sources suggest moving left to front (H01, H03), others suggest no change (H08, H14).  

---

## Evidence from Trajectories

- **K1**: Swap in BOTH_RIGHT (H01, H06, H10, H13, H15, H17, H20). Move left G to front in SPLIT (H02, H06, H07, H08, H10, H16, H19).  
- **K2**: Swap in SPLIT (H01, H04, H07, H08, H10, H11, H13, H14, H16, H18, H19, H20). No change in BOTH_RIGHT (H02, H07, H09, H12, H14, H17, H19).  
- **K3**: Swap in SPLIT (H01, H04, H07, H08, H10, H11, H13, H14, H16, H18, H19, H20). No change in BOTH_RIGHT (H01, H03, H08, H13, H14, H20).  

---

## Notes on Conflicts

- **K1**: The rule for BOTH_LEFT is unresolved due to conflicting evidence.  
- **K2**: The rule for BOTH_LEFT and BOTH_RIGHT is unresolved.  
- **K3**: The rule for BOTH_LEFT and BOTH_RIGHT is unresolved.  

**Terminal Outcome**: The goal is achieved within the budget (reward=1) in some cases, but unresolved rules may affect outcomes in untested scenarios. Always verify the most commonly observed behavior for each key and branch.  
```