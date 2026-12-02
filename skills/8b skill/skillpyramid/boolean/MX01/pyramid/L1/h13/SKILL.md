---
name: mx-mx01-h13
description: |
  Skill Induction for H13 with standardized condition evaluation reuse
---

**Skill Induction for H13**  
This skill evaluates email priority using the standardized condition-evaluation-priority process. The email meets **a (service failure)**, **b (customer's business affected)**, and **c (no workaround)**, triggering **Condition 1 (P0)**. However, the submitted label was **P3**, indicating a potential policy ambiguity or misclassification. The system's default (P3) was applied, possibly due to an untested edge case (e.g., overlapping conditions or misinterpretation of "urgent" as non-urgent). Future cases should strictly prioritize Condition 1 when all three facts are true, while verifying if executive status or urgency overrides other conditions in ambiguous scenarios.  

**Instance-Specific Guidance**:  
- **Condition 1 (a ∧ b ∧ c)** is explicitly met, suggesting **P0** is correct.  
- **Condition 2 (d ∨ e ∨ f)** is also met (e and f are true), but the policy's order of conditions may prioritize Condition 1 over Condition 2.  
- **Unresolved Alternative**: The feedback may reflect a policy error or a misinterpretation of "urgent" as non-urgent.  
- **Recommendation**: Re-evaluate Condition 1's precedence in cases where multiple conditions apply.  

**Label**: P0 (based on Condition 1)  
**Feedback**: Incorrect (submitted P3, correct P0)  
**Unresolved**: Ambiguity in condition prioritization when multiple conditions are true.

## Purpose
Analyzes email priority using a standardized condition evaluation process to determine P0-P3.

## When to Use
- When assessing email priority according to organizational policies
- When evaluating service failure, business impact, or urgent requests

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: email priority assessment | provides: priority level]
2. Confirm priority level matches the first true condition in the evaluation order
3. Ensure no condition is evaluated after a higher-priority condition is met

## Verification
- Confirm priority level matches the first true condition in the evaluation order
- Validate that the condition evaluation process follows strict priority order

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- No condition can override a higher-priority condition
- Default (P3) only applies if all conditions are false

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
