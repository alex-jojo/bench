---
name: mx09-h15
description: |
  Assign P1 priority based on deadline or executive sender, with priority overrides from shared rules.
---

# MX09-H15: Deadline or Executive Sender to P1

## Purpose
Assign **P1** priority when an email contains a stated deadline (d) or is sent by an executive (e), after checking for higher-priority conditions.

## When to Use
- The email includes a deadline (d)
- The sender is an executive (e)
- Higher-priority conditions (like service failure or executive sender) have not already triggered P0

## Inputs / Expected Context
- Email content with a deadline (d)
- Sender role (e)
- Prior validation that check-executive-or-service-failure conditions are not met

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0]  
   - If this skill returns true (executive or service failure), assign **P0** and stop evaluation.
2. If no higher-priority conditions are met, check for a stated deadline (d). If true, assign **P1**.
3. If neither condition is met, proceed to evaluate other factors or use the default priority.

## Verification
- Confirm that **P0** is assigned when check-executive-or-service-failure conditions are met.
- Ensure **P1** is assigned when a deadline (d) exists and no higher-priority rules apply.

## Constraints / Guardrails
- This skill only applies when higher-priority conditions (like executive sender) have not already triggered P0.
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true.

## Output
- **P1** priority when deadline (d) is present and no higher-priority rules apply.
