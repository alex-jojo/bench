

# Skill for Instance Q10: Card Rearrangement Rules

## **Application Procedure**  
Before each press:  
1. Identify the color inspected by the chosen key (K1: G, K2: B, K3: R).  
2. Locate the two cards of that color in the queue.  
3. Determine the **branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on their positions:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in 1–3, one in 4–6.  
4. Apply the **supported rule** for the key and branch (see below).  
5. If the branch has **unresolved cases** or **conflicting rules**, prioritize **tested branches** (e.g., K1/BOTH_RIGHT, K3/BOTH_LEFT) and avoid assumptions for untested cases.  

---

## **Conditional Rules**  

### **K1 (Green)**  
- **BOTH_LEFT**:  
  - Move position 6 to front, then copy positions 1–5 in order. *(H02, H12)*  
  - Swap positions 1 and 6. *(H12)*  
  - Move both green cards to positions 2 and 3, with position 6 moved to 1. *(H15)*  
  - **Unresolved**: Inconsistent behavior across sources (e.g., H02 vs. H15).  

- **SPLIT**:  
  - Swap positions 1 and 3. *(H11, H17)*  
  - Move the left green card to position 1. *(H16)*  
  - **Unresolved**: No universal rule confirmed (e.g., H19 shows no change in some SPLIT cases).  

- **BOTH_RIGHT**:  
  - Swap positions 4 and 6. *(H03)*  
  - Rotate the right half left by one position (positions 4–6 → 5–6–4). *(H05)*  
  - Swap positions 4 and 6. *(H13)*  
  - **Unresolved**: Inconsistent behavior (e.g., H03 vs. H05).  

---

### **K2 (Blue)**  
- **BOTH_LEFT**:  
  - Swap positions 3 and 5. *(H03, H09)*  
  - Move the second blue card (position 3) to 5. *(H04)*  
  - **Unresolved**: No universal rule confirmed (e.g., H03 vs. H04).  

- **SPLIT**:  
  - Move the left blue card to position 2 and the right blue card to position 5. *(H01)*  
  - Swap the left blue card to position 6 and the right blue card to position 3. *(H10)*  
  - Rotate positions 2–6 left by one. *(H11)*  
  - Move the left blue card to position 6 and the right to position 3. *(H16)*  
  - Move the first blue card to 2 and the second to 5. *(H20)*  
  - **Unresolved**: Inconsistent behavior across sources (e.g., H01 vs. H10 vs. H20).  

- **BOTH_RIGHT**:  
  - Move position 4 to front, then copy positions 1–3 and 5–6. *(H02)*  
  - Swap the two blue cards in positions 4–6. *(H13)*  
  - **Unresolved**: No universal rule confirmed (e.g., H02 vs. H13).  

---

### **K3 (Red)**  
- **BOTH_LEFT**:  
  - Move the first red card (position 1) to 6 and the second (position 3) to 2. *(H01)*  
  - Shift both red cards right by one position (positions 3→4, 4→5). *(H04)*  
  - Move the second red card (position 2) to 1 and the first (position 1) to 6. *(H03)*  
  - Rotate the first three positions left once (e.g., [R18, G74, R39] → [G74, R39, B9]). *(H18)*  
  - **Unresolved**: Inconsistent behavior (e.g., H01 vs. H04).  

- **SPLIT**:  
  - Move the left red card to position 3. *(H01)*  
  - Swap the left red card to position 1 and the right to 3. *(H14)*  
  - Shift both red cards right by one position. *(H16)*  
  - Swap positions 1 and 5. *(H09)*  
  - Move the left red card to position 1 and the right to 3. *(H20)*  
  - **Unresolved**: Inconsistent behavior (e.g., H01 vs. H14).  

- **BOTH_RIGHT**:  
  - Swap positions 2 and 6. *(H09, H12)*  
  - Move position 6 to position 2 and copy positions 1, 6, 3–5. *(H02)*  
  - **Unresolved**: No universal rule confirmed (e.g., H09 vs. H02).  

---

## **Unresolved Cases**  
1. **K1 (Green):**  
   - **BOTH_LEFT** and **SPLIT** have inconsistent rules (e.g., H02 vs. H15, H11 vs. H19).  
   - **BOTH_RIGHT** behavior is inconsistent (H03 vs. H05).  

2. **K2 (Blue):**  
   - **BOTH_LEFT** and **BOTH_RIGHT** rules are untested in most sources.  
   - **SPLIT** has conflicting actions (e.g., H01 vs. H10 vs. H20).  

3. **K3 (Red):**  
   - **BOTH_LEFT** and **BOTH_RIGHT** rules are untested in most sources.  
   - **SPLIT** has inconsistent behavior (e.g., H01 vs. H14).  

---

## **Notes**  
- **Confirmed Rules:** Use for tested branches (e.g., K1/BOTH_RIGHT, K3/BOTH_LEFT).  
- **Unconfirmed Rules:** Avoid assumptions; treat as unknown.  
- **Terminal Reward:** Achieved in H08, H17 via supported rules.  

**Trajectory Evidence:** H01–H20.