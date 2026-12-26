---
name: HT-ht08-h07
description: |
  **Provisional Skill for Instance H07** with reuse for condition checks via atomic operation.
---

# Provisional Skill for Instance H07
## Purpose
Verify if "Songting Hotel" is ruled out when e = true, c = true, d = false, a = false, and f = false using shared atomic condition checks.

## When to Use
When evaluating hotel selection for scenarios where the lead guest is visiting for the first time and has a three-night stay, but with early arrival and solo travel.

## Inputs / Expected Context
- Condition identifiers (a, e, c, d, f)
- Task-specific data for each condition (e.g., meeting time, travel mode, stay duration, etc.)

## Workflow
1. [reuse skill: atomic-condition-check | when: check condition a | provides: a's boolean value]
2. [reuse skill: atomic-condition-check | when: check condition e | provides: e's boolean value]
3. [reuse skill: atomic-condition-check | when: check condition c | provides: c's boolean value]
4. [reuse skill: atomic-condition-check | when: check condition d | provides: d's boolean value]
5. [reuse skill: atomic-condition-check | when: check condition f | provides: f's boolean value]
6. If all conditions (a = false, e = true, c = true, d = false, f = false) are confirmed, rule out "Songting Hotel" as the valid choice.

## Verification
- Confirm reuse of atomic-condition-check for each condition (a, e, c, d, f).
- Validate that condition values match the scenario (a = false, e = true, c = true, d = false, f = false).
- Ensure "Songting Hotel" is excluded under these constraints.

## Constraints / Guardrails
- Relies on accurate input data for each condition.
- Does not evaluate other conditions (b) or alternative labels.
- Assumes atomic-condition-check correctly evaluates all specified conditions.

## Output
Confirmation that "Songting Hotel" is not the valid choice under the specified conditions.
