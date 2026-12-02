

# Skill for Instance Q06: Card Rearrangement Rules

## Application Procedure

1. **Before each key press**, identify the distribution of the inspected color's cards:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in positions 1–3, one in positions 4–6

2. **Apply the corresponding rule** for the pressed key (K1, K2, or K3) based on the observed distribution. Use the rules below for supported cases.

3. **Avoid assumptions** for untested cases (e.g., K1 in SPLIT, K2 in SPLIT, K3 in BOTH_LEFT). These require further observation.

---

## Conditional Rules

### **K1 (Inspects G - Green)**

- **BOTH_LEFT**:
  - Swap the second G card (position 2) with position 3, and the third card (position 3) with position 4.  
    *(Observed in H08, H15)*
- **BOTH_RIGHT**:
  - Swap positions 1 and 3 of the left half.  
    *(Observed in H03, H06)*
- **SPLIT**:
  - Move the right G card (position 6) to position 4.  
    *(Observed in H08)*  
  - *Alternative*: Swap positions 4 and 6.  
    *(Observed in H18)*

**Unresolved**: Inconsistent behavior in SPLIT cases (e.g., H05: no effect vs. H18: swap 4↔6). Further testing required.

---

### **K2 (Inspects B - Blue)**

- **BOTH_LEFT**:
  - Swap the first B card (position 1) with position 4, and the second B card (position 2) with position 3.  
    *(Observed in H01, H15)*
- **BOTH_RIGHT**:
  - Swap the leftmost B card (position 4) with position 2, and the rightmost B card (position 6) with position 6 (no change).  
    *(Observed in H02, H15)*  
  - *Alternative*: Swap positions 2 and 6.  
    *(Observed in H20)*
- **SPLIT**:
  - Move the left B card to position 2 and the right B card to position 3.  
    *(Observed in H01, H06)*  
  - *Alternative*: Rotate the entire queue left by one.  
    *(Observed in H19)*

**Unresolved**: SPLIT behavior varies (e.g., H01 vs. H19). No universal rule confirmed.

---

### **K3 (Inspects R - Red)**

- **BOTH_LEFT**:
  - Swap the first card in the left half (position 1) with the first card in the right half (position 4).  
    *(Observed in H08)*  
  - *Alternative*: Swap positions 1 and 5.  
    *(Observed in H04, H15)*
- **BOTH_RIGHT**:
  - No effect.  
    *(Observed in H06)*  
  - *Alternative*: Reverse the right half (positions 4–6).  
    *(Observed in H03)*
- **SPLIT**:
  - Move the left R card to position 1 and the right R card to position 4.  
    *(Observed in H05, H06)*  
  - *Alternative*: Swap positions 1 and 6.  
    *(Observed in H14)*

**Unresolved**: BOTH_LEFT and BOTH_RIGHT behaviors are inconsistent across sources. Need more data to confirm.

---

## Unresolved Cases

1. **K1 (G)**:
   - **SPLIT**: Inconsistent outcomes (no effect vs. swaps).  
   - **BOTH_RIGHT**: No confirmed rule (H05: no effect vs. H03: swap 1↔3).

2. **K2 (B)**:
   - **SPLIT**: Multiple conflicting rules (move to positions 2/3 vs. rotate queue).  
   - **BOTH_LEFT/BOTH_RIGHT**: Partially tested, but not universally validated.

3. **K3 (R)**:
   - **BOTH_LEFT**: Inconsistent swaps (1↔4 vs. 1↔5).  
   - **BOTH_RIGHT**: No effect vs. reverse right half.  
   - **SPLIT**: Multiple swap patterns (1↔6 vs. 1↔4).

---

## Applicability

- **Supported Rules**: Use the above rules for observed cases (e.g., K2 in BOTH_LEFT, K3 in SPLIT).
- **Unobserved Cases**: Avoid assumptions for untested configurations (e.g., K1 in SPLIT, K3 in BOTH_LEFT).
- **Conflict Resolution**: If a case appears in multiple sources with conflicting outcomes, prioritize rules with broader evidence (e.g., H15 for K2 in BOTH_LEFT).

**Note**: This skill synthesizes 20+ trajectories. Apply rules with caution, and prioritize testing unresolved cases to refine the skill further.