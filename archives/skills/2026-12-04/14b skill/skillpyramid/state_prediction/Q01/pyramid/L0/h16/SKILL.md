---
name: state-prediction-q01-h16
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**  
  - *BOTH_LEFT:* Pressing K1 swaps the two red cards when both are in positions 1–3 (observed in step 5 of trajectory H16: R91/R92 swapped from positions 1/4 to 1/2).  
  - *SPLIT:* Pressing K1 swaps the split red cards (observed in step 4 of H16: R92/R91 moved from positions 1/4 to 1/2; exact mechanism requires further testing).  

- **K2 (B):**  
  - *SPLIT:* Pressing K2 swaps the split blue cards (observed in steps 3 and 6 of H16: B38/B67 swapped in positions 2/5 and 3/5).  

**Unresolved Cases:**
- **K3 (G):** Only one example (step 1 of H16) where both green cards were in the left half (positions 1/3). Pressing K3 moved them to positions 2/6, but the rule (e.g., rotation, swap, or relocation) is unconfirmed due to insufficient data.  
- **K1 (R):** The SPLIT case effect (step 4) may involve moving the right red card to the front and the left red card to position 2, but this is untested in other scenarios.  

**Applicability:**  
- Use K1 to swap red cards when both are in the left half or split.  
- Use K2 to swap blue cards when split.  
- Avoid assuming K3’s behavior until more data is available.  

**Evidence:**  
- Confirmed via trajectory H16 steps 1–6.  
- Unresolved cases remain speculative (e.g., K3’s rule, K1’s SPLIT mechanics).  

---  
This skill prioritizes confirmed actions while acknowledging gaps in the data.
