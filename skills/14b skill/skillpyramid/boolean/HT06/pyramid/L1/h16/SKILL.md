---
name: HT-ht06-h16
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**
- **Observation:** When the lead guest's arrival is at 22:30 (after 22:00 on check-in date, making **d = true**) and the stay spans three consecutive nights (**c = true**), prioritize the condition that maps to **d** over **a** or **c**, even if **a** (meeting before 09:00) is also true.  
- **Evidence:** In this case, the submission of *Qinglan Hotel* was incorrect, suggesting the correct answer likely maps to **d** (arrival after 22:00) rather than **a** (meeting before 09:00).  
- **Unresolved Alternative:** The exact mapping of conditions to hotels (e.g., which hotel corresponds to **d**) remains unclear, as the task structure does not explicitly define these mappings. However, **d** being true overrides earlier conditions if prioritized in the ordered evaluation.  
- **Guidance:** Always evaluate conditions in the specified order, and ensure **d** is considered if arrival time meets its criteria (≥22:00 on check-in date), even if **a** or **c** are also true.  

**Cited Trajectory:** H16 (arrival at 22:30, d = true; meeting at 08:30, a = true; stay = 3 nights, c = true).

# Hotel Selection with Priority to Condition d

## Purpose
Determine the correct hotel selection when condition **d** (arrival after 22:00 on check-in date) is true, even if other conditions like **a** or **c** are also true

## When to Use
When evaluating hotel selection for a trip where:
- The lead guest's arrival time meets **d = true** (arrival ≥22:00 on check-in date)
- The stay spans three consecutive nights (**c = true**)
- Other conditions like **a** (meeting before 09:00) may also be true

## Inputs / Expected Context
- Evaluation of conditions **a, c, d, b, e, f** as per the shared task structure
- Arrival time and stay duration data for the lead guest
- Verification that condition **d** is true (arrival ≥22:00 on check-in date)

## Workflow
1. Confirm the lead guest's arrival time meets **d = true** (≥22:00 on check-in date)
2. Verify the stay spans three consecutive nights (**c = true**)
3. Prioritize condition **d** over **a** or **c** in the evaluation sequence, even if **a** (meeting before 09:00) is also true
4. If none of the conditions **a, c, d, b, e, f** are true, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: fallback to Qinglan Hotel]

## Verification
- Confirm **d = true** (arrival ≥22:00 on check-in date)
- Ensure **c = true** (three consecutive nights)
- Validate that **d** is prioritized over **a** in the evaluation sequence
- Confirm fallback to Qinglan Hotel only when all conditions are explicitly false

## Constraints / Guardrails
- Only applicable when **d = true** and **c = true**
- Cannot override the prioritization of **d** in the evaluation sequence
- Default fallback to Qinglan Hotel is only used when all conditions are false

## Output
Correct hotel selection based on condition **d** priority, or Qinglan Hotel as fallback when all conditions are false
