---
name: state-prediction-q12-h15
description: |
  Skill: Color-Based Rearrangement Rules
---

```markdown
## Skill: Color-Based Rearrangement Rules

**Supported Rules:**
- **BOTH_LEFT → BOTH_RIGHT**: When both cards of the assigned color are in positions 1–3 (left half), pressing the key moves them to positions 4–6 (right half).  
  *Evidence:* Trajectory H15, Step 1 (K1: Blue). Initial blue cards at positions 2–3 (BOTH_LEFT) → after press, blue cards at positions 3–4 (BOTH_RIGHT).  
- **SPLIT → BOTH_LEFT**: When one card is in the left half and the other in the right (SPLIT), pressing the key moves both to the left half.  
  *Evidence:* Trajectory H15, Step 2 (K2: Green). Initial green cards at positions 2 (left) and 6 (right) (SPLIT) → after press, green cards at positions 2–3 (BOTH_LEFT).  

**Unresolved Cases:**
- **BOTH_LEFT → BOTH_LEFT**: Pressing the key when both cards are in the left half may sometimes move them to the left (e.g., Step 3: K2: Green, initial positions 2–3 → after press, positions 1–2). This contradicts the initial rule and requires further observation.  
- **BOTH_RIGHT → ?**: No evidence of this case in the trajectory.  

**Applicability:**  
These rules apply to the instance where the inspection_colors map is {"K1": "B", "K2": "G", "K3": "R"} and the queue contains six distinct cards. The skill assumes consistent rearrangement rules per key and case, as per the problem's constraints.  

**Note:** The third step (K2: Green) introduces an untested possibility that pressing a key when both cards are in the left half may move them to the left, not the right. This could indicate a variant rule or an exception, but it is not yet confirmed by additional data.
```
