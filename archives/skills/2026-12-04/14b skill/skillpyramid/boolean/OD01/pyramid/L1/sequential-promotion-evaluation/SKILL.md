---
name: sequential-promotion-evaluation
description: |
  **Abstract Pattern for Sequential Promotion Evaluation**
---

**Abstract Pattern for Sequential Promotion Evaluation**  
This skill represents the shared logic across all instances: evaluating ordered conditions (combinations of facts a-f) in sequence to determine the first applicable promotion. Each condition is a logical combination of facts (e.g., e AND f, b AND d), and the first true condition determines the promotion label. If no conditions are met, the default "No promotion" applies. The pattern emphasizes strict condition prioritization and promotion mapping consistency across all scenarios.

## Purpose
Define the core logic of evaluating promotions based on ordered conditions and fact combinations.

## When to Use
When determining the correct promotion for an order by checking conditions in a predefined sequence.

## Inputs / Expected Context
- A set of six binary facts (a-f) representing order attributes.
- A list of three ordered conditions, each being a logical combination of facts.
- Four possible promotion labels: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
1. **Initialize**: Start with the default promotion "No promotion".
2. **Evaluate Conditions in Order**: 
   - Check the first condition (e.g., e AND f). If true, apply the corresponding promotion (e.g., "Free shipping") and stop.
   - If false, proceed to the second condition (e.g., b AND d). If true, apply the corresponding promotion (e.g., "CNY 20 off") and stop.
   - If false, proceed to the third condition (e.g., a AND e). If true, apply the corresponding promotion (e.g., "Double points") and stop.
3. **Default**: If all three conditions are false, apply the default "No promotion".

## Verification
- Confirm that the first true condition in the sequence was used to determine the promotion.
- Ensure no higher-priority condition was overlooked or misapplied.

## Constraints / Guardrails
- The order of conditions is critical; changing the sequence may alter the promotion outcome.
- Each condition must be a distinct logical combination of facts (no overlaps or contradictions).
- The default "No promotion" applies only when all three conditions are false.

## Output
The correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first true condition in the ordered sequence.
