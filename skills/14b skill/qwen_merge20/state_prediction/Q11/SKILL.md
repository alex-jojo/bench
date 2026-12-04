

# Skill for Instance Q11: Card Rearrangement Rules

## Application Procedure
1. **Before each press**, identify the **two cards** of the color assigned to the chosen key (K1: R, K2: G, K3: B).
2. Determine their **distribution**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in positions 1–3, one in positions 4–6.
3. **Apply the corresponding rule** for the key and case. If the case is untested, proceed with caution and prioritize tested rules.

---

## Conditional Rules

### **K1 (Red - R)**
- **BOTH_RIGHT (positions 4–6):**  
  - **Swap positions 2 ↔ 5** (observed in H01, H20).  
  - **Move the rightmost R to position 2** (H05).  
  - **Rotate the first three elements left by one** (H03, H07).  
  - **Swap positions 5 ↔ 2** (H11).  
  - **Swap positions 2 ↔ 5** is the most consistent rule across sources.  

- **SPLIT (one in 1–3, one in 4–6):**  
  - **Swap positions 1 ↔ 3** (H03).  
  - **Rotate the first three elements left** (H07).  
  - **Move the left R to position 1, right R to position 3** (H17).  
  - **Swap positions 1 ↔ 3** is supported by H03 and H07.  

- **BOTH_LEFT (positions 1–3):**  
  - **Swap positions 4 ↔ 5** (H18).  
  - **Swap positions 2 ↔ 5** (H14).  
  - **Unresolved**: No clear rule.  

---

### **K2 (Green - G)**
- **BOTH_RIGHT (positions 4–6):**  
  - **Rotate the queue left by 1** (H01, H20).  
  - **Swap positions 4 ↔ 6** (H03).  
  - **Rotate the queue left by 1** is supported by H01 and H20.  

- **SPLIT (one in 1–3, one in 4–6):**  
  - **Swap positions 4 ↔ 6** (H01, H03, H13).  
  - **Move the right G to position 6** (H13).  
  - **Swap positions 4 ↔ 6** is consistent.  

- **BOTH_LEFT (positions 1–3):**  
  - **Swap positions 1 ↔ 2 and 3 ↔ 4** (H02).  
  - **Move the left G to position 2, right G to position 4** (H12).  
  - **Unresolved**: No clear rule.  

---

### **K3 (Blue - B)**
- **BOTH_LEFT (positions 1–3):**  
  - **Swap positions 1 ↔ 4** (H01, H16, H18).  
  - **Move the left B to position 2, right B to position 5** (H02).  
  - **Swap positions 1 ↔ 4** is supported by H01 and H16.  

- **BOTH_RIGHT (positions 4–6):**  
  - **Swap positions 3 ↔ 6** (H01).  
  - **Swap positions 5 ↔ 6** (H11).  
  - **Unresolved**: No clear rule.  

- **SPLIT (one in 1–3, one in 4–6):**  
  - **Move the left B to position 2, right B to position 5** (H02).  
  - **Swap positions 3 ↔ 4** (H03).  
  - **Swap positions 2 ↔ 3 and 5 ↔ 6** (H03).  
  - **Unresolved**: Conflicting rules (H02 vs. H03).  

---

## Unresolved Cases
- **K1 (R):**  
  - **BOTH_LEFT** and **BOTH_RIGHT** cases are untested.  
  - **SPLIT** behavior may vary (H02 vs. H03 vs. H17).  

- **K2 (G):**  
  - **BOTH_LEFT** and **BOTH_RIGHT** cases are untested.  

- **K3 (B):**  
  - **SPLIT** behavior is inconsistent (H02 vs. H03).  
  - **BOTH_LEFT** and **BOTH_RIGHT** rules are untested in some sources.  

- **General:**  
  - **No rule** confirms deterministic behavior for untested configurations.  
  - **Single-trajectory observations** may not generalize (e.g., K3/SPLIT in H02 vs. H03).  

---

## Notes
- **Apply tested rules** for confirmed cases (e.g., K1/BOTH_RIGHT → swap 2↔5).  
- **Avoid assumptions** for untested scenarios (e.g., K1/BOTH_LEFT, K3/SPLIT).  
- **Terminal reward** (1) in H04 suggests successful application of confirmed rules.  

---  
*Synthesized from 20 sources (H01–H20) for instance Q11. Use with caution for untested cases.*