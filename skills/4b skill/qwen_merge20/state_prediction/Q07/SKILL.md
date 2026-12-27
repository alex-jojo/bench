

# Skill: Key Press Rearrangement Rules for Q07 Instance

## Application Procedure

1. **Identify the Key and Color**: Determine the key (K1, K2, K3) and its associated color (B, R, G).  
2. **Determine the Case**: Check the positions of the two cards of the key's color:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in each half.  
3. **Apply the Rule**: Use the corresponding rule for the key and case.  
4. **Handle Unresolved Cases**: If the rule is unclear, refer to the unresolved cases below.

---

## Conditional Rules

### **K1 (B)**  
- **BOTH_LEFT**: Swap the two B cards with the two cards in the right half (positions 4–6).  
- **BOTH_RIGHT**: Swap the two B cards with the two cards in the left half (positions 1–3).  
- **SPLIT**: Move the **left B card** to the right half, and the **right B card** remains in the right half.  

### **K2 (R)**  
- **BOTH_LEFT**: Swap the two R cards with the two cards in the right half (positions 4–6).  
- **BOTH_RIGHT**: Swap the two R cards with the two cards in the left half (positions 1–3).  
- **SPLIT**: Move the **left R card** to the right half, and the **right R card** remains in the right half.  

### **K3 (G)**  
- **BOTH_LEFT**: Swap the two G cards with the two cards in the right half (positions 4–6).  
- **BOTH_RIGHT**: Swap the two G cards with the two cards in the left half (positions 1–3).  
- **SPLIT**: Move the **right G card** to the left half.  

---

## Unresolved Cases

1. **K3 (G) in SPLIT**:  
   - Some sources (H01, H14) indicate that the queue remains unchanged, which may be an exception or untested scenario.  
   - This contradicts the majority of sources (H02–H20) that suggest the right G card moves to the left.  

2. **K1 (B) in SPLIT**:  
   - Some sources suggest the right B card moves to the left, but the majority (H02–H20) describe the left B card moving to the right.  
   - This rule is consistent with the observed trajectories in most cases.  

3. **K2 (R) in SPLIT**:  
   - Some sources (H02, H03, H04) suggest the right R card moves to the left, but the majority (H06–H20) describe the left R card moving to the right.  
   - This rule aligns with the majority of evidence.  

4. **K3 (G) in BOTH_LEFT/BOTH_RIGHT**:  
   - Some sources (H01, H14) have conflicting behavior, but the majority (H02–H20) describe swapping with the opposite half.  

---

## Notes

- **K1, K2, and K3** follow consistent rules for **BOTH_LEFT** and **BOTH_RIGHT** cases based on the majority of sources.  
- **SPLIT** cases for K1 and K2 are generally consistent with moving the left card to the right half.  
- **K3 (G)** in SPLIT is primarily supported by moving the right card to the left, but exceptions (H01, H14) remain unverified.  
- The rule from **H17** (swapping other color's cards) is not consistently supported by the majority of sources and is excluded in favor of the position-based rules.  

---

## Terminal Reward

- Reaching the target state (recorded target) ends the attempt with reward 1.  
- Exhausting the budget elsewhere earns 0.  
- A press that leaves the queue unchanged still costs one action.  

This skill synthesizes the most supported rules from the 20 sources, resolving conflicts where possible and preserving unresolved cases for further validation.