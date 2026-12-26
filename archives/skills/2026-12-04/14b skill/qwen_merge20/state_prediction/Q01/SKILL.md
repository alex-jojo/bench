

# Instance Q01: Card Rearrangement Skill

## Application Procedure
Before each key press, determine the positions of both cards of the inspected color. Use the following rules based on their configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) and the key pressed. If a case is unresolved, avoid assumptions and defer to further testing.

---

## Conditional Rules

### **K1 (Red - R)**
- **SPLIT** (one R in 1–3, one in 4–6):  
  - Move the **right R** to position 1 and the **left R** to position 2.  
  *(Confirmed in H01, H03, H06, H08, H10, H17, H19, H20.)*  

- **BOTH_LEFT** (both R in 1–3):  
  - **Swap the two R cards.**  
  *(Confirmed in H04, H06, H10, H13, H19, H20. H09 and H12 suggest moving the rightmost R to the end; this may vary.)*  

- **BOTH_RIGHT** (both R in 4–6):  
  - **Swap the two R cards.**  
  *(Confirmed in H05, H13, H19. H12 suggests moving the rightmost R to the end; this is untested in most cases.)*  

---

### **K2 (Blue - B)**
- **SPLIT** (one B in 1–3, one in 4–6):  
  - **Swap the two B cards.**  
  *(Confirmed in H01, H02, H03, H04, H08, H10, H11, H14, H15, H17, H18, H19, H20.)*  

- **BOTH_LEFT** (both B in 1–3):  
  - **Move the rightmost B in the left half to the end (position 6).**  
  *(Confirmed in H05, H12, H13, H19. H02 and H09 suggest different rules; this is untested in most cases.)*  

- **BOTH_RIGHT** (both B in 4–6):  
  - **Move the leftmost B in the right half (position 4) to the front (position 1).**  
  *(Confirmed in H02, H03, H04, H10, H12, H13, H17, H20.)*  

---

### **K3 (Green - G)**
- **SPLIT** (one G in 1–3, one in 4–6):  
  - **Move the right G to position 6.**  
  *(Confirmed in H02, H05, H14, H15, H18, H19. H03, H04, H17 suggest swapping or moving to specific positions; this is untested in most cases.)*  

- **BOTH_LEFT** (both G in 1–3):  
  - **Move the rightmost G to the end (position 6) and the leftmost G to position 1.**  
  *(Confirmed in H03, H04, H13. H09, H19, H20 suggest different rules; this is untested in most cases.)*  

- **BOTH_RIGHT** (both G in 4–6):  
  - **Swap the two G cards.**  
  *(Confirmed in H03, H04, H06, H10, H12, H13, H17, H20.)*  

---

## Unresolved Cases
- **K1 (R):**  
  - Behavior when both R cards are in the **right half (BOTH_RIGHT)** may involve swapping or moving the rightmost to the end (H12, H20).  
  - Behavior when both R cards are in the **left half (BOTH_LEFT)** may vary (H09, H12).  

- **K2 (B):**  
  - Behavior when both B cards are in the **left half (BOTH_LEFT)** may involve moving the rightmost B to the end or other actions (H02, H09).  
  - Behavior when both B cards are in the **right half (BOTH_RIGHT)** is untested in some sources (H18).  

- **K3 (G):**  
  - Behavior when both G cards are **split** or in the **left half (BOTH_LEFT)** is inconsistent across sources (H03, H04, H06, H17, H19).  

---

## Notes
- **Consistency:** The same key and case must use the same rule (e.g., K2 with SPLIT always swaps).  
- **Unresolved Cases:** Avoid assumptions for untested scenarios (e.g., K1 with BOTH_RIGHT, K3 with SPLIT).  
- **Citations:** Rules are derived from trajectories H01–H20, with conflicts noted where multiple interpretations exist.  

---  
This skill applies to the observed states in the given instance. Use with caution for untested configurations.