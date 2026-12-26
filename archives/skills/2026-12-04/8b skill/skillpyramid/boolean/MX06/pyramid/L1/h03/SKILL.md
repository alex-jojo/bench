---
name: mx-mx06-h03
description: |
  Determines email priority using shared condition evaluation logic
---

### Skill:  
**When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), or f (urgent request) are present, use the shared condition-evaluation-logic skill to determine priority.**

**Observations:**  
- **Condition 3 (e AND f)** is false because the sender is not an executive (e = false), even though f = true.  
- **Condition 2 (c AND d)** is false because d = false (no deadline).  
- **Condition 1 (a AND b)** is false (service and customer business are unaffected).  
- The default (P3) is applied via the shared evaluation logic.  

**Unresolved Alternative:**  
If the sender were an executive (e = true) and requested urgent action (f = true), condition 3 (e AND f) would trigger P2. However, in this case, e = false, so the urgency alone does not elevate priority beyond the default.  

**Instance-Specific Guidance:**  
- Prioritize emails with executive senders (e = true) requesting urgent action (f = true) as P2.  
- Avoid defaulting to P3 if urgent requests (f = true) are present unless e = false and other conditions (a, b, c, d) are unmet.  
- Verify deadlines (d) and workarounds (c) explicitly, as their absence may influence priority.  

**Trajectory ID:** H03

# Priority Determination

## Purpose
Determines email priority (P0-P3) using shared condition evaluation logic

## When to Use
- When evaluating email priority according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), or f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: a, b, c, d, e, f | provides: priority]

## Verification
- Confirm priority level matches first true condition
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Each condition uses unique facts from a-f
- Default P3 only applies when all conditions are false
- Priority mapping: P0 > P1 > P2 > P3
