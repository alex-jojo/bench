---
name: HT-ht05-h18
description: |
  Selects a hotel based on condition evaluation using the standardized process.
---

# Hotel Selection for Instance H18

## Purpose
Determines the appropriate hotel by evaluating conditions a, b, c, d, e, f in sequence using the standardized condition-evaluation-process.

## When to Use
When selecting a hotel for an instance where conditions a, e, f are evaluated in sequence, with priority given to the first true condition.

## Inputs / Expected Context
- Observations for conditions a, b, c, d, e, f.
- A default hotel option for when all conditions are false.

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a, b, c, d, e, f are evaluated | provides: sequential condition mapping]

1. Trigger the condition-evaluation-process with the provided conditions and default hotel.
2. Return the selected hotel from the process's output.

## Verification
Confirm that the condition-evaluation-process returns the correct hotel based on the first true condition. Validate that the default is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- The first true condition determines the selection; no overrides are allowed.
- The default hotel is only used if all conditions are false.

## Output
The selected hotel based on the first true condition or the default option.
