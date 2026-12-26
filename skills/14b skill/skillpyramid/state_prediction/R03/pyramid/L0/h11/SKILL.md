---
name: state-prediction-r03-h11
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Supported Rule:**  
- **Button K2 (CD)**: When the relationship between C and D is *indirect*, pressing K2 adds the track **CD**.  

**Observations from Trajectory H11:**  
- **Step 5**: Before: `["AC", "AD", "DE"]` (C and D are connected via A → indirect). Pressing K2 (CD) added `CD`, making the relationship direct.  
- This aligns with the rule: *indirect → add CD*.  

**Unresolved Cases:**  
- Other button presses (K1, K3) and relationship states (direct, disconnected) lack consistent patterns in this trajectory.  
- **Step 6**: Pressing K2 (CD) when the relationship is *direct* (CD already exists) added `AE` instead of removing CD, contradicting a potential "direct → remove CD" rule.  

**Evidence and Limitations:**  
- The rule for K2 is supported by one observed step (H11, Step 5).  
- No evidence rules out alternative explanations (e.g., K2 might target other tracks in different states).  
- The trajectory’s reward (`0`) suggests the goal was not met, but this does not invalidate the derived rule.  

**Future Application:**  
Use the rule for K2 (CD) when the relationship is indirect. For other buttons or relationships, further data is needed.
