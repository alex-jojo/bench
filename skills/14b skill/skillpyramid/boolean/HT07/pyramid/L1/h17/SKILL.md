---
name: HT-ht07-h17
description: |
  **Provisional Skill for Instance H17:** Select Hechuan Hotel when e (first visit) and b (train travel) are true; fall back to Qinglan Hotel when all six conditions (a-f) are false.
---

# Provisional Skill for Instance H17

## Purpose
Select Hechuan Hotel when the lead guest's first visit (e = true) and final intercity leg is a train (b = true). If these conditions are not met, fall back to Qinglan Hotel using the default selection process.

## When to Use
This skill is used when the lead guest's first visit (e) and final intercity leg is a train (b) are true. If not, it reuses the default Qinglan Hotel selection when all six conditions (a-f) are false.

## Inputs / Expected Context
- Evaluation of conditions e (first visit) and b (train travel).
- Availability of the default-qinglan-hotel-selection skill for fallback.

## Workflow
1. Verify that the lead guest's first visit (e = true) and final intercity leg is a train (b = true).
2. If both conditions are true, select Hechuan Hotel.
3. If either condition is false, check if all six conditions (a-f) are false.
4. [reuse skill: default-qinglan-hotel-selection | when: all six conditions (a-f) are false | provides: Qinglan Hotel selection]

## Verification
- Confirm that Hechuan Hotel is selected when e and b are both true.
- Ensure that Qinglan Hotel is selected via the default-qinglan-hotel-selection skill when all six conditions (a-f) are false.

## Constraints / Guardrails
- This skill assumes ordered condition evaluation (a → b → c → default) as per the shared task structure.
- Fallback to Qinglan Hotel only occurs when all six conditions (a-f) are explicitly false.

## Output
Hechuan Hotel is selected when e and b are true; otherwise, Qinglan Hotel is selected via the default process.
