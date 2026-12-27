

**Skill Output:**  
When pressing a key, the two cards of the associated color are swapped based on their positions:  
- **BOTH_LEFT (both in positions 1–3):** Swap the two cards within the first half.  
- **BOTH_RIGHT (both in positions 4–6):** Swap the two cards within the second half.  
- **SPLIT (one in each half):** Swap the two cards and move the one from the first half to the second half and vice versa.  

**Rules:**  
- **K1 (G):** Swap green cards in the same half or split them.  
- **K2 (B):** Swap blue cards in the same half or split them.  
- **K3 (R):** Swap red cards in the same half or split them.  

**Unresolved Cases:**  
- Trajectory H03 (K1, BOTH_RIGHT) shows no change in green card positions, suggesting a potential exception.  
- Trajectory H11 (K3, SPLIT) results in no clear pattern, indicating possible ambiguity in the rule for SPLIT.  

**Evidence:**  
- H01 (K2, SPLIT): Blue cards at positions 2–3 after swap.  
- H02 (K1, SPLIT): Green cards at positions 3–4 after swap.  
- H04 (K2, SPLIT): Blue cards at positions 5–6 after swap.  
- H07 (K2, BOTH_RIGHT): Blue cards remain in positions 4–5.  

This skill applies the observed swapping logic across cases, with unresolved exceptions noted for further investigation.