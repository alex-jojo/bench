

### Skill for Instance Q10

**Key Rules for Rearrangement:**

- **K1 (Green)**  
  - **BOTH_LEFT**: Move the right green to the end of the left half (position 3), and the left green to the start of the right half (position 4).  
    *Example: H03 step 2*  
  - **BOTH_RIGHT**: Move the left green to the end of the left half (position 3), and the right green to the start of the right half (position 4).  
    *Example: H17 step 1*  
  - **SPLIT**: Move the left green to the end of the left half (position 3), and leave the right green unchanged.  
    *Example: H01 step 2*  

- **K2 (Blue)**  
  - **BOTH_LEFT**: Move the right blue to the end of the right half (position 5 or 6).  
    *Example: H03 step 1*  
  - **BOTH_RIGHT**: Move the left blue to the beginning of the left half (position 1).  
    *Example: H02 step 1*  
  - **SPLIT**: Move the left blue to the beginning of the left half (position 1), and leave the right blue unchanged.  
    *Example: H05 step 1*  

- **K3 (Red)**  
  - **BOTH_LEFT**: Move the right red to the beginning of the left half (position 2), and the left red to the end of the right half (position 6).  
    *Example: H01 step 3*  
  - **BOTH_RIGHT**: Move the left red to the beginning of the right half (position 4), and the right red to the end of the right half (position 6).  
    *Example: H07 step 5*  
  - **SPLIT**: Move the right red to the beginning of the left half (position 1), and the left red to the end of the left half (position 3).  
    *Example: H07 step 3*  

**Unresolved Cases:**  
- No counterexamples found for the above rules across trajectories.  
- All transitions align with the inferred behavior for each key and branch.  

**Applicability:**  
- Use these rules to predict the next state after a key press by identifying the color's card positions and applying the corresponding rearrangement.  
- Always verify the card positions (1–3 for left, 4–6 for right) before applying the rule.  

**Citations:**  
- Trajectories H01, H02, H03, H05, H07, H17, and others support the rules.