---
name: state-prediction-q12-h20
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Supported Rules:**  
1. **K3 (R) - BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K3 swaps the first and last elements of the queue.  
   - *Evidence*: Trajectory H20, Step 1: Initial `["G65","G41","B12","R66","R74","B6"]` → After K3: `["B6","G41","B12","R66","R74","G65"]` (G65 and B6 swapped).  

2. **K2 (G) - BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K2 swaps positions 1 and 4.  
   - *Evidence*: Trajectory H20, Step 5: Before `["R74","B6","B12","G65","R66","G41"]` → After K2: `["G65","R74","B6","B12","R66","G41"]` (R74 and G65 swapped).  

3. **K2 (G) - SPLIT**: When green cards are split (one in positions 1–3, one in 4–6), pressing K2 swaps the third and sixth positions.  
   - *Evidence*: Trajectory H20, Step 2: Before `["B6","G41","B12","R66","R74","G65"]` → After K2: `["B6","G41","G65","R66","R74","B12"]` (B12 and G65 swapped).  

4. **K1 (B) - SPLIT**: When blue cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps the first and fifth positions.  
   - *Evidence*: Trajectory H20, Step 3: Before `["B6","G41","G65","R66","R74","B12"]` → After K1: `["R74","B6","G41","G65","R66","B12"]` (B6 and R74 swapped).  

**Unresolved Cases:**  
- **K2 (G) - SPLIT (positions 3 and 4)**: Trajectory H20, Step 4 shows that pressing K2 swaps positions 3 and 4 when green cards are split between positions 3 and 4. This contradicts the earlier SPLIT rule for K2 (positions 2 and 6). The rule for SPLIT may depend on the specific split configuration, but this requires further testing.  
- **K1 (B) - BOTH_LEFT/BOTH_RIGHT**: No observations test K1 when both blue cards are in the same half.  
- **K2 (G) - BOTH_LEFT**: No observations test K2 when both green cards are in positions 1–3.  

**Applicability:**  
- Apply the supported rules for the observed cases. For untested scenarios (e.g., both cards in the same half), avoid assumptions.  

**Caveats:**  
- The SPLIT rule for K2 may not be universal; further data is needed to confirm consistency.  
- The same key may have different rearrangement rules depending on the split configuration.  

---  
This skill is derived from the trajectory H20 and applies to the inspection colors defined in the instance.
