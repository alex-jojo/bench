---
name: MX-mx08-h06
description: |
  Skill Induction with priority evaluation delegation
---

**Skill Induction**  
In this instance, the email's conditions establish that **b (customer's business is affected)** is true, triggering the first condition. Despite the presence of **f (urgent request)** and **d (deadline)**, the evaluation order prioritizes condition 1, leading to **P0**. The submitted label **P3** was incorrect, confirming that **b** alone suffices to elevate priority to **P0**.  

**Key Observations**:  
- **Condition 1 (b)** is true, overriding other conditions (e.g., **f** or **d**).  
- **f** (urgent request) and **d** (deadline) are secondary but do not alter the outcome due to evaluation order.  
- **Unresolved Alternative**: If **b** were false but **f** and **d** were true, would the priority shift to **P2** (condition 3)? This remains untested.  

**Guidance**: Prioritize **P0** when **b** is true, regardless of other conditions. For cases with **f** or **d** but no **b**, evaluate **f** first (condition 3) for **P2**.

# Priority Evaluation Logic

## Purpose
Evaluates email priority by delegating to a shared prioritization logic skill.

## When to Use
- When determining priority for an email based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: evaluate-priority-conditions | when: conditions are evaluated | provides: priority level]
2. Use output from evaluate-priority-conditions to determine final priority

## Verification
- Confirm priority matches the first true condition in the ordered list
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order via shared skill
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
