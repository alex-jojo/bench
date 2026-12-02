---
name: mx-mx09-h10
description: |
  Determines email priority by evaluating urgency, deadlines, and executive requests through a standardized condition-checking process
---

# MX-mx09-h10: Urgency-Based Priority Assignment

## Purpose
Assigns email priority (P0-P3) by evaluating urgency, deadlines, and executive requests using a standardized condition-checking process

## When to Use
- When assessing email urgency based on explicit requests or implied deadlines
- When evaluating executive-level communications
- When standard priority rules need to be applied without custom overrides

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: email priority evaluation | provides: structured condition checking]
2. If the email explicitly requests urgent or immediate action (fact f):
   - Verify if this overrides other conditions per organizational policy
   - Confirm deadline (d) status if implied in context
3. If the email contains an executive sender (fact e) but no explicit urgency:
   - Evaluate if this warrants elevated priority (P1) based on policy
4. If no conditions apply:
   - Assign default priority (P3) as per organizational guidelines

## Verification
- Confirm condition checks align with priority-assignment-conditions logic
- Validate that urgent requests (f) are prioritized appropriately
- Ensure executive (e) and deadline (d) factors are evaluated in correct order
- Cross-check with historical feedback records for consistency

## Constraints / Guardrails
- **Policy Compliance**: Must strictly follow P0 > P1 > P2 > P3 hierarchy
- **Condition Precedence**: Explicit urgency (f) always overrides implied deadlines (d)
- **Executive Override**: Executives (e) can only elevate priority if no a/b/c conditions apply
- **Deadline Handling**: Implied deadlines require explicit verification before prioritization

## Output
- **P0** for explicit urgent requests (f) or service failures (a)
- **P1** for executive requests (e) or critical deadlines (d)
- **P2** for non-urgent but time-sensitive matters
- **P3** as default for routine communications
