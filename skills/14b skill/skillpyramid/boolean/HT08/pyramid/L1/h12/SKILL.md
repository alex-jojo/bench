---
name: HT-ht08-h12
description: |
  **Skill Induction with Reuse:**
---

**Skill Induction:**  
For trips with a three-night stay (c = true) and no early arrival (d = false), the lead guest's travel mode (flight, b = false) and prior visit (e = false) do not override the default. The correct hotel is determined by the first true condition, which here is **c (three consecutive nights)**. Since "Qinglan Hotel" was submitted but marked incorrect, the default or another condition must map to a different option. **Unresolved:** The exact mapping of conditions to hotels requires further data, but **c = true** likely points to a hotel other than Qinglan.  

**Instance-Specific Guidance:**  
If the three conditions are **a (false), c (true), and e (false)**, the first true condition is **c**, which corresponds to a hotel other than Qinglan. Historical feedback confirms "Qinglan Hotel" is incorrect here, so prioritize the hotel associated with **c = true**.  

# Check Hotel Selection with Reuse
## Purpose
Determine the correct hotel for a trip based on conditions, reusing atomic checks for individual facts.

## When to Use
When evaluating hotel selection for a business trip with specific conditions (a, c, e, etc.).

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting start time on the morning after check-in
- Check-in and check-out dates
- Booking confirmation details
- Lead guest's travel history
- Destination city
- Total number of travelers
- Lead guest's inclusion in the count

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluate condition a | provides: boolean for condition a]
2. [reuse skill: atomic-condition-check | when: evaluate condition c | provides: boolean for condition c]
3. [reuse skill: atomic-condition-check | when: evaluate condition e | provides: boolean for condition e]
4. Evaluate the three conditions in order: a, c, e. Use the first true condition to select the hotel.
5. If all conditions are false, apply the default hotel selection.

## Verification
- Confirm the meeting time against the check-in date using atomic-condition-check for condition a.
- Validate the three-night stay via atomic-condition-check for condition c.
- Verify first-visit status using atomic-condition-check for condition e.
- Ensure the first true condition is correctly prioritized.

## Constraints / Guardrails
- Assumes accurate data for all inputs.
- Does not consider other conditions (b, d, f) unless explicitly required.
- The default hotel must be explicitly defined in the system.

## Output
Correct hotel selection based on the first true condition or default.
