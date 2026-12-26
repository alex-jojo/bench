---
name: state-prediction-r12-h02
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationship (with CD toggle reuse)
---

### Skill: Button Action Rules Based on Inspection Pair Relationship

**Supported Rules:**

1. **K1 (AB):**  
   - **If AB is direct (track exists):** Remove track **BE**.  
   - *Evidence:* Step 3 of trajectory H02 (before: AB, AD, BE → after: AB, AD).  
   - *Unresolved:* No other observations for K1 to confirm consistency.

2. **K2 (CD):**  
   - [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

3. **K3 (BE):**  
   - **If BE is direct (track exists):** Add track **AD**.  
     - *Evidence:* Step 1 of H02 (before: AB, AC, BE → after: AB, AC, AD, BE).  
   - **If BE is disconnected (no route between B and E):** Add track **BD**.  
     - *Evidence:* Step 5 of H02 (before: AB, AD, CD → after: AB, AD, BD, CD).  

**Applicability:**  
- Rules apply when the inspection pair’s relationship (direct/indirect/disconnected) is determined before the button press.  
- Edits target specific tracks (e.g., BE, AD, BD) based on the button and relationship.  

**Unresolved Cases:**  
- K1 has only one observation; further data is needed to confirm the rule always applies.  
- K3’s indirect case lacks evidence beyond the observed example.  

**Conclusion:**  
The button press modifies the map by adding/removing specific tracks based on the inspection pair’s pre-press relationship. K2 now delegates CD toggling to the `toggle-cd-track` skill, which is consistently validated across all trajectories. Remaining rules retain their original logic but require further validation for edge cases.
