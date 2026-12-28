---
name: state-prediction-q08-h14
description: |
  Skill: Key Press Rearrangement Rules
---

```markdown
### Skill: Key Press Rearrangement Rules

**Supported Rules:**
- **K1 (G):** When both G cards are in the **right half** (positions 4-6), swap them with the card at position 1.  
- **K1 (G):** When both G cards are **split** (one in each half), move them to the right half (positions 4-6).  
- **K2 (R):** When both R cards are in the **left half** (positions 1-3), swap them with the card at position 1.  
- **K3 (B):** When both B cards are **split** (one in each half), swap them.  

**Applicability:**
- **K1 (G):** Applied in steps where G cards are in the right half or split.  
- **K2 (R):** Applied in steps where R cards are in the left half.  
- **K3 (B):** Applied in steps where B cards are split.  

**Unresolved Cases:**
- The rule for K3 (B) when both cards are in the right half (BOTH_RIGHT) is unclear, as no evidence exists in the provided trajectories.  
- The rule for K1 (G) when cards are in the left half (BOTH_LEFT) is not explicitly tested.  

**Evidence:**
- **K1 (G):** Step 3 (BOTH_RIGHT → swapped to positions 1 and 5). Step 4 (SPLIT → moved to positions 4 and 5).  
- **K2 (R):** Step 2 (BOTH_LEFT → swapped to positions 2 and 3).  
- **K3 (B):** Step 1 (SPLIT → no swap, but R cards swapped).  

**Note:** The observed behavior for K3 (B) in step 1 is inconsistent with the rule for split (no swap), suggesting potential ambiguity or untested cases.  
```
