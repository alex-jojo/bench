---
name: mx-priority-determination
description: |
  Determines email priority by delegating condition evaluation to a standardized skill
---

### Email Priority Determination

**Purpose**  
Evaluates email urgency using a standardized condition-checking process to assign priority levels P0-P3.

**When to Use**  
- When determining the priority of an email based on service failure, business impact, workaround availability, deadlines, executive involvement, or urgent requests.

**Inputs / Expected Context**  
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

**Workflow**  
1. [reuse skill: condition-priority-evaluation | when: conditions are evaluated | provides: priority determination]  
2. Return the priority level assigned by the referenced skill

**Verification**  
- Confirm the referenced skill processes the six facts in order and applies the first true condition's priority.  
- Ensure no conditions are evaluated after the first true one.

**Constraints / Guardrails**  
- Must pass all six facts (a, b, c, d, e, f) to the delegated skill.  
- Conditions must be evaluated in the exact order defined by the referenced skill.

**Output**  
- Priority level P0, P1, P2, or P3 based on the first true condition.
