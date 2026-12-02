---
name: state-prediction-q05-h05
description: |
  Applies color-position-based rearrangement rules using shared atomic operations for card position transitions
---

### Provisional Skill: Color-Specific Rearrangement Rules

**Supported Rules:**
1. **Split → Move to Left/Right Based on Key:**
   - When the two cards of the color are **split** (one in left half, one in right half), pressing the key moves both cards to the **left half** if the key is **K1 (B)** or **K2 (R)**, and to the **right half** if the key is **K3 (G)**.  
   - Example:  
     - **K3 (G)** on split (e.g., step 2: G cards at positions 2 and 5 → moved to positions 4 and 6).  
     - **K1 (B)** on split (e.g., step 4: B cards at positions 2 and 4 → moved to positions 1 and 3).  

2. **Same Half → Move to Split:**
   - When both cards of the color are in the **same half** (left or right), pressing the key moves them to a **split** configuration (one in each half).  
   - Example:  
     - **K2 (R)** on BOTH_LEFT (step 1: R cards at 1 and 3 → moved to positions 2 and 4).  
     - **K3 (G)** on BOTH_RIGHT (step 3: G cards at 4 and 6 → moved to positions 1 and 6).  

**Unresolved Cases:**
- **Inconsistency in Step 7:** Pressing **K1 (B)** on BOTH_LEFT (positions 1 and 2) resulted in **no change**, contradicting the expected split. This may indicate an exception, an untested case, or a misinterpretation of the rule.  

**Applicability:**
- This skill applies to instances where the same key-color mapping and rearrangement rules are used.  
- **Untested Possibility:** The rule might vary if both cards are already in the left/right half and the key is pressed again.  

**Citation:**  
Trajectory H05 (steps 1–7) provides evidence for these rules, though exceptions like step 7 highlight unresolved cases.

[reuse skill: color-position-rearrangement | when: color-based key press | provides: position-state driven card movement]
