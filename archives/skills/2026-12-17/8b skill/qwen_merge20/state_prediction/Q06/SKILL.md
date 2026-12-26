

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q06

## Application Procedure
1. **Before pressing a key**, determine the color (G, B, R) and the positions of the two cards of that color in the queue.
2. **Classify the position case**:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
3. **Apply the corresponding rule** for the key and case (see below). 
4. **If the case is unresolved**, refer to the "Unresolved Cases" section for guidance.

---

## Supported Rules

### **Key K1 (Green, G)**

- **BOTH_LEFT** (positions 1–3):  
  - **Rule**: Swap the two G cards with the two rightmost cards in the queue.  
  - **Example**: `[G1, G2, B3, B4, B5, B6]` → `[B3, B4, B5, B6, G1, G2]` (swap G1/G2 with B5/B6).  
  - **Source**: H08, H12, H16.

- **SPLIT** (one card in 1–3, one in 4–6):  
  - **Rule**: Move the right G card to position 6, swapping with the card at position 6.  
  - **Example**: `[G1, B2, B3, B4, B5, G6]` → `[G1, B2, B3, B4, B5, G6]` (no change in some cases; see H01, H05).  
  - **Note**: Conflicting behavior observed in H03 and H05; may vary.

- **BOTH_RIGHT** (positions 4–6):  
  - **Rule**: Swap the two G cards with the two leftmost cards in the queue.  
  - **Example**: `[B1, B2, B3, G4, G5, G6]` → `[G4, G5, G6, B1, B2, B3]` (swap G4/G5 with B1/B2).  
  - **Source**: H08, H12, H16.

---

### **Key K2 (Blue, B)**

- **BOTH_LEFT** (positions 1–3):  
  - **Rule**: Move the left B card to position 2, the right B card to position 4.  
  - **Example**: `[B1, B2, B3, B4, B5, B6]` → `[B2, B1, B3, B4, B5, B6]` (swap B1 and B2; B3 remains).  
  - **Source**: H01, H02, H05, H12.

- **BOTH_RIGHT** (positions 4–6):  
  - **Rule**: Move the right B card to position 2, the left B card to position 4.  
  - **Example**: `[B1, B2, B3, B4, B5, B6]` → `[B1, B5, B3, B4, B2, B6]` (swap B5 and B2; B4 and B6 remain).  
  - **Source**: H02, H05, H12.

- **SPLIT** (one card in 1–3, one in 4–6):  
  - **Rule**: Move the left B card to position 1, the right B card to position 5.  
  - **Example**: `[B1, B2, B3, B4, B5, B6]` → `[B1, B2, B3, B4, B5, B6]` (no change in some cases; see H01, H05).  
  - **Note**: Conflicting behavior observed in H03 and H05; may vary.

---

### **Key K3 (Red, R)**

- **BOTH_LEFT** (positions 1–3):  
  - **Rule**: Move the left R card to position 5, the right R card to position 6.  
  - **Example**: `[R1, R2, R3, B4, B5, B6]` → `[R1, R2, B4, B5, R3, B6]` (swap R3 with B5).  
  - **Source**: H01, H02, H05, H12.

- **BOTH_RIGHT** (positions 4–6):  
  - **Rule**: Swap the two R cards.  
  - **Example**: `[B1, B2, B3, R4, R5, R6]` → `[B1, B2, B3, R5, R4, R6]` (swap R4 and R5).  
  - **Source**: H02, H05, H12.

- **SPLIT** (one card in 1–3, one in 4–6):  
  - **Rule**: Move the left R card to position 4, the right R card to position 5.  
  - **Example**: `[R1, B2, B3, B4, B5, R6]` → `[R1, B2, B3, R1, B5, R6]` (swap R1 with B4).  
  - **Note**: Conflicting behavior observed in H03 and H05; may vary.

---

## Unresolved Cases

1. **K1 (G) SPLIT**:  
   - Some sources (H01, H05) show no change, while others (H03) suggest swapping positions 4 and 6.  
   - **Uncertainty**: Behavior depends on specific card positions.

2. **K2 (B) BOTH_LEFT**:  
   - No evidence in trajectory H03 or H05.  
   - **Uncertainty**: Rules may vary for both cards in the left half.

3. **K3 (R) SPLIT**:  
   - Conflicting examples in H03 and H05 (e.g., H03 swaps 4 and 6, H05 swaps 3 and 6).  
   - **Uncertainty**: Position-dependent behavior.

4. **K1 (G) BOTH_RIGHT**:  
   - No evidence in trajectory H03 or H05.  
   - **Uncertainty**: Rules may vary for both cards in the right half.

5. **K2 (B) SPLIT**:  
   - Conflicting examples in H03 and H05 (e.g., H03 swaps 4 and 6, H05 swaps 1 and 5).  
   - **Uncertainty**: Position-dependent behavior.

---

## Observations

- **Consistent Rules**:  
  - K2's BOTH_LEFT and BOTH_RIGHT rules are supported by multiple sources (H01, H02, H05, H12).  
  - K3's BOTH_LEFT and BOTH_RIGHT rules are supported by multiple sources (H01, H02, H05, H12).  
  - K1's BOTH_LEFT and BOTH_RIGHT rules are supported by H08, H12, and H16.  

- **Terminal Reward**:  
  - Trajectory H06 and H10 achieve a reward of 1, confirming the validity of the rules for observed cases.  
  - Trajectory H03 and H09 achieve a reward of 0, indicating the goal was not reached within the budget, but intermediate steps validate the rules.

- **Edge Cases**:  
  - Rules for SPLIT cases (K1, K2, K3) may vary based on specific card positions.  
  - Unobserved cases (e.g., K2 BOTH_LEFT, K3 SPLIT) require further testing.

---

## Notes

- **Rule Precedence**:  
  - If a rule applies to a specific case (e.g., K2 BOTH_LEFT), it takes precedence over general rules.  
  - Conflicting rules for the same case are unresolved and should be treated as exceptions.

- **Action Cost**:  
  - Pressing a key always costs one action, even if the queue remains unchanged.

- **Goal State**:  
  - The terminal reward of 1 confirms the goal state is achievable using the supported rules.  
  - The terminal reward of 0 indicates the goal was not reached within the budget, but the rules are validated for intermediate steps.

```