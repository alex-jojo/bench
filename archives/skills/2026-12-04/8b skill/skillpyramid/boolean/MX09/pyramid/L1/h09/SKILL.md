---
name: mx-mx09-h09
description: |
  Evaluates email priority using the standardized condition-checking skill
---

# Email Priority Evaluation Skill

## Purpose
Determines email priority by delegating to the standardized condition-checking skill, ensuring consistent evaluation of six priority factors.

## When to Use
- When assessing email urgency based on organizational policy
- When any of the six conditions (a-f) are present in the email
- When other priority rules (e.g., executive override) are not applicable

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. **Delegate Evaluation**: Use [reuse skill: priority-assignment-conditions | when: priority evaluation | provides: structured condition checking]
2. **Follow Standard Logic**: The referenced skill evaluates conditions in order: (a OR b OR c) → P0; (d OR e) → P1; f → P2; default P3
3. **Special Case Handling**: If a service failure (a) occurs without a deadline (d), and the sender is an executive (e) with an explicit urgent request (f), the priority defaults to P3 only if the customer's business is unaffected (b is false) and no workaround (c) is available

## Verification
- Confirm the reuse reference is correctly implemented
- Validate that the referenced skill handles standard condition prioritization
- Cross-check special case handling with historical feedback records

## Constraints / Guardrails
- **Delegation Requirement**: Must use the standardized skill for condition evaluation
- **Non-Negotiable**: The referenced skill's logic takes precedence over local overrides
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence (1 > 2 > 3)

## Output
- **P0** when a, b, or c is true
- **P1** when d/e apply but a/b/c are false
- **P2** when f is true but Conditions 1-2 are false
- **P3** as default when no conditions are met
