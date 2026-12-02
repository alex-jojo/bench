---
name: mx-mx08-h07
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a = true), delegate to the priority determination logic. This ensures consistent handling of service failure scenarios across all email evaluation processes.

# MX-MX08-H07

## Purpose
Evaluate email priority by delegating to a standardized priority determination workflow when a service failure is reported.

## When to Use
- When an email reports a service failure (a = true).
- When the email requires consistent handling of service failure scenarios.

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. Check if the email reports a service failure (a = true).  
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: a = true | provides: priority determination logic]
2. If the above condition is met, the delegated skill handles the priority assignment based on the full condition-checking process.
3. If no service failure is reported, follow the default priority rules as defined in the broader skill.

## Verification
- Confirm the reuse reference to the priority determination skill is applied when a = true.
- Ensure the delegated skill correctly assigns P0 for service failure scenarios.

## Constraints / Guardrails
- Reuse reference is only applicable when a = true.
- The delegated skill's logic must correctly prioritize service failures as per the full condition-checking process.
- Default priority rules apply only when no service failure is reported.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and default rules, with priority assigned via the delegated skill for service failure cases.
