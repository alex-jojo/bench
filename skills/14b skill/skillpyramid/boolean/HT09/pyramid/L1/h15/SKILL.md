---
name: HT-ht09-h15
description: |
  Provisional Skill for Instance H15 with shared evaluation logic
---

# Provisional Skill for Instance H15

## Purpose
Determine the correct hotel selection for a business trip using a shared evaluation mechanism, while addressing instance-specific condition conflicts.

## When to Use
When evaluating hotel selection for instance H15, where condition a (early meeting) was true but the submission was incorrect, suggesting potential overrides by d (arrival time) or e (first visit).

## Inputs / Expected Context
- Trip details with evaluated conditions: a (true), d (true), e (true), f (false)
- Hotel mappings defined in separate skills
- Reuse of shared evaluation logic for condition ordering

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation needed | provides: hotel selection based on ordered conditions]
2. Pass conditions a, d, e, and f to the shared evaluation mechanism
3. Verify that the shared logic evaluates conditions in the order a → b → c → d → e → f
4. Confirm that the first true condition (a in this case) maps to the correct hotel
5. Resolve discrepancies by checking if hotel mappings or condition order differ from shared logic

## Verification
- Confirm shared evaluation order (a → d → e) aligns with task structure
- Validate hotel mapping for condition a matches expected output
- Ensure incorrect submission was due to mapping/feedback issues, not evaluation logic

## Constraints / Guardrails
- Shared evaluation order must be strictly followed
- Hotel mappings must be explicitly defined in separate skills
- Condition truth values must be accurately passed to the shared logic

## Output
Hotel selection result from shared evaluation, with resolution of instance-specific conflicts
