---
name: MX-mx03-h19
description: |
  **Skill:**
---

Delegate P0 priority assignment to the `executive-urgent-action-p0` rule when both e (executive sender) and f (urgent request) are true. This ensures consistent prioritization across all priority rules.  

**Observations from H19:**  
- **e** (executive sender) and **f** (urgent request) were both true.  
- Despite a stated deadline (**d**), the combination of **e** and **f** triggered **P0**.  
- No evidence contradicts this rule (e.g., no case where **e** and **f** co-occurred with a lower priority).  

**Unresolved Alternatives:**  
- Could **d** (deadline) alone justify **P0** in some cases? Not confirmed here, as **e** and **f** were present.  
- Could **e** alone (without **f**) justify **P0**? Not tested in this trajectory.  

**Instance-Specific Guidance:**  
- Always delegate to `executive-urgent-action-p0` if **e** and **f** are both true.  
- For other scenarios, evaluate subsequent conditions (e.g., deadlines, service failures).

# Executive Urgent Action P0 Priority Rule (H19)

## Purpose
Trigger P0 priority by delegating to the `executive-urgent-action-p0` rule when an executive explicitly requests urgent action, overriding other conditions.

## When to Use
When both e (sender is an executive) and f (urgent request) are true.

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent or immediate action)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]
2. If P0 is assigned via reuse, skip further condition evaluation.

## Verification
- Confirm e and f are both true in the email.
- Validate that the priority is set to P0 via the reuse reference.
- Ensure no other conditions are evaluated after P0 assignment.

## Constraints / Guardrails
- This rule is managed by the reused skill `executive-urgent-action-p0`.
- Does not apply if either e or f is false.

## Output
P0 priority assigned.
