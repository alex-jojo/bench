---
name: state-prediction-q03-h07
description: |
  Skill: Color-Specific Rearrangement Based on Positional Cases
---

### Skill: Color-Specific Rearrangement Based on Positional Cases  

**Supported Rules:**  
1. **BOTH_LEFT/RIGHT Case:**  
   - Pressing a key (K1/K2/K3) moves the two cards of its color to the opposite half (LEFT → RIGHT, RIGHT → LEFT).  
   - **Example:**  
     - K1 (G): Initial positions 4–5 (RIGHT) → moved to 3–4 (LEFT) in step 1.  
     - K3 (B): Split positions 1 and 6 (SPLIT) → moved to 5–6 (RIGHT) in step 3.  
     - K2 (R): Split positions 2 and 5 (SPLIT) → moved to 3 and 5 (partially RIGHT) in step 6.  

2. **SPLIT Case:**  
   - Pressing a key moves the **left card** of its color to the right half, leaving the right card unchanged.  
   - **Example:**  
     - K1 (G): Split positions 2–3 (LEFT) → moved one G to position 1 (LEFT) in step 5.  
     - K2 (R): Split positions 2–5 → moved R69 (position 2) to position 3 (LEFT) in step 6.  

**Unresolved Cases:**  
- **BOTH_LEFT Case Inconsistency:**  
  - In step 2, pressing K1 (G) when both G cards were in the LEFT (positions 3–4) did not alter their positions. This contradicts the "opposite half" rule, suggesting the rule may not apply universally or may require additional conditions (e.g., card order or budget constraints).  

**Evidence:**  
- Trajectory `H07` demonstrates the rules for BOTH_LEFT/RIGHT and SPLIT cases.  
- The terminal reward (1) confirms the goal was achieved via these rules.  

**Limitations:**  
- The rule for BOTH_LEFT may not always apply (e.g., step 2).  
- Unobserved scenarios (e.g., SPLIT with both cards in the same half) remain untested.  

This skill is provisional and should be validated against additional trajectories.
