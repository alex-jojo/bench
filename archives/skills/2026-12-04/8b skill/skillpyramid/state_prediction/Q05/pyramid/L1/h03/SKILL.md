---
name: state-prediction-q05-h03
description: |
  Skill that delegates color-position-based rearrangement to a standardized skill for trajectory-specific logic
---

### Skill:  
**Delegates color-position-based rearrangement to a standardized skill.**  

**Applicability:**  
- **For K1 (B), K2 (R), K3 (G):** When the color cards are in positions 1–3 (BOTH_LEFT), 4–6 (BOTH_RIGHT), or split (one in each half), the action triggers the standardized rearrangement rule.  

**Unresolved Cases:**  
- The original rule's adjacency-based swapping logic is replaced with the standardized color-position-rearrangement skill, which handles positional states uniformly.  

**Evidence:**  
- Trajectory H03:  
  - **Step 1 (K2/R split):** Now handled by the standardized skill's split rule (swap left/right positions).  
  - **Steps 2–4 (K1/B split):** Now handled by the standardized skill's split rule.  

**Note:** This skill is now fully reusable via the `color-position-rearrangement` skill.  

[reuse skill: color-position-rearrangement | when: color cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT state | provides: standardized position-based rearrangement]
