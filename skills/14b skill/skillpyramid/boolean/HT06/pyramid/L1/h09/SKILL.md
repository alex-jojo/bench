---
name: HT-ht06-h09
description: |
  **Provisional Skill for Instance H09 with Default Fallback**
---

**Provisional Skill for Instance H09**  
- **Observations**:  
  - Arrival at 23:00 (after 22:00) → **d = true**.  
  - High-speed train (intercity leg) → **b = true**.  
  - First visit to the city → **e = true**.  
  - Two travelers (including lead guest) → **f = true**.  
  - Meeting starts at 08:30 (before 09:00) → **a = true**.  
  - Stay is one night (not ≥3 nights) → **c = false**.  

- **Key Inference**:  
  The arrival after 22:00 (**d = true**) and the train-based intercity leg (**b = true**) likely trigger a condition that maps to a hotel other than **Hechuan Hotel** (submitted answer).  

- **Unresolved Alternatives**:  
  - **a = true** (meeting before 09:00) might also influence the decision, but the feedback rules out Hechuan Hotel as the correct label.  
  - The default option (if all conditions fail) is not explicitly tested here.  

- **Guidance for Future Cases**:  
  When **d = true** (arrival after 22:00) and **b = true** (train), avoid **Hechuan Hotel**. Prioritize conditions involving **d** and **b** over others (e.g., **a** or **e**) in such scenarios.  

**Cited Trajectory**: H09.

# Provisional Hotel Selection for Instance H09

## Purpose
Select the appropriate hotel for instance H09 based on evaluated conditions, with a fallback to Qinglan Hotel if all conditions are false

## When to Use
When evaluating hotel selection for instance H09 with specific condition states (a, c, d, b, e, f)

## Inputs / Expected Context
- Evaluated truth values for conditions a, c, d, b, e, and f
- Hotel selection rules for instance H09

## Workflow
1. Evaluate conditions a, c, d, b, e, and f based on trip itinerary details
2. If any condition is true, apply the corresponding hotel selection rule
3. If all conditions are explicitly false:
   [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: fallback hotel selection]
4. Confirm the selected hotel matches the instance's expected outcome

## Verification
- Confirm condition evaluations align with trip itinerary details
- Ensure no conflicting hotel selection rules are triggered
- Validate fallback to Qinglan Hotel occurs only when all conditions are false

## Constraints / Guardrails
- Only applicable to instance H09's specific condition mapping
- Cannot override explicit rule triggers for true conditions
- Fallback mechanism only activates when all conditions are explicitly false

## Output
Hotel selection decision for instance H09 (either Hechuan Hotel or Qinglan Hotel based on conditions)
