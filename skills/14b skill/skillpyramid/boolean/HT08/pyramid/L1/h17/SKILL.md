---
name: HT-ht08-h17
description: |
  **Skill:**
---

If the lead guest is on their first visit (e = true) and arrives by train (b = true), prioritize a hotel other than Yunbo Hotel. This case invalidates Yunbo as the correct choice under these circumstances, indicating that the first true condition (e AND b) maps to a different hotel.  

**Observations:**  
- e = true (first visit), b = true (train arrival), and c = true (≥3 nights).  
- The submitted label "Yunbo Hotel" was incorrect, ruling it out for this combination of conditions.  
- Unresolved: Which hotel corresponds to the (e AND b) condition? Alternative explanations depend on mapping between conditions and labels.  

# Check First Visit and Train Arrival
## Purpose
Determine if the lead guest is on their first visit (e = true) and arrived by train (b = true), which invalidates Yunbo Hotel as an option.

## When to Use
When evaluating hotel selection for trips where the lead guest's first visit and train arrival are both true.

## Inputs / Expected Context
- Lead guest's travel history (for e)
- Final intercity travel mode (for b)
- Hotel selection conditions (e.g., e AND b)

## Workflow
1. [reuse skill: atomic-condition-check | when: condition = e | provides: first-visit status]
2. [reuse skill: atomic-condition-check | when: condition = b | provides: train-arrival status]
3. If both e = true and b = true, prioritize a hotel other than Yunbo Hotel.
4. Return the corresponding hotel based on the mapping of (e AND b) to the available options (Songting, Hechuan, Qinglan).

## Verification
- Confirm e = true via atomic-condition-check with condition = e.
- Confirm b = true via atomic-condition-check with condition = b.
- Ensure Yunbo Hotel is excluded when both conditions are true.

## Constraints / Guardrails
- Only applies when e = true AND b = true.
- Does not consider other conditions (a, c, d, f) directly.
- Assumes accurate travel history and arrival mode data.

## Output
Hotel selection result based on the (e AND b) condition, excluding Yunbo Hotel.
