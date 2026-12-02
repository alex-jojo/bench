---
name: ht-ht09-h09
description: |
  Hotel selection based on condition evaluation and lead guest travel details
---

# Hotel Selection with Condition Evaluation

## Purpose
Selects the appropriate hotel based on condition evaluation order and lead guest travel characteristics.

## When to Use
- Hotel selection requires condition-based prioritization
- The lead guest's travel method and trip characteristics are known
- Condition evaluation order (a → b → c) is standardized

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option
- Lead guest's intercity travel method
- Trip participant count

## Workflow
[reuse skill: condition-evaluation-order | when: conditions a/b/c need evaluation | provides: ordered condition checking]
1. Evaluate conditions a, b, and c using the standardized order
2. If condition b (train arrival) is true, select hotel based on train-specific mapping
3. If condition a (early meeting) is true, apply morning-focused hotel selection
4. If condition c (consecutive nights) is true, prioritize extended stay options
5. If all conditions fail, apply default hotel selection

## Verification
- Confirm condition evaluation follows a → b → c sequence
- Validate train-specific hotel mapping when condition b is true
- Ensure default logic activates when all conditions fail
- Check that hotel selection aligns with trip characteristics

## Constraints / Guardrails
- Must be used with defined condition-to-hotel mappings
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case
- Train-specific mapping only applies to conventional passenger trains

## Output
- Selected hotel based on first true condition or default logic
- Explicit indication of which condition triggered the selection
