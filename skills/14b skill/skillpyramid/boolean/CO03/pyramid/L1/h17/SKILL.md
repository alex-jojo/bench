---
name: CO-co03-h17
description: |
  **Skill:**
---

Delegates file path evaluation to the shared ordered-path-evaluation logic, with explicit focus on cases where `models` directory overrides `sdk/tests/` rules.

**Observations from H17:**  
- Confirmed `models` directory takes precedence over `sdk/tests/` rule.  
- Verified `@example/sdk-tooling` is correct for paths containing `models`, `v2`, or `generated` at any depth.  

**Unresolved Alternatives:**  
- `sdk/tests/` alone may still map to `@example/quality` under specific conditions.  

**Future Guidance:**  
- Always defer to ordered-path-evaluation for systematic evaluation order.  
- Confirm `models` override behavior through explicit reuse reference.  

# CO-co03-h17: Path Evaluation with Model Override

## Purpose
Evaluate file paths for team ownership using the ordered-path-evaluation logic, with explicit emphasis on `models` directory precedence.

## When to Use
When evaluating file paths that may contain `models`, `v2`, or `generated` directories, or fall under `sdk/tests/` with `.py` files.

## Inputs / Expected Context
- A file path to evaluate
- Access to the ordered-path-evaluation skill for systematic condition checking

## Workflow
1. [reuse skill: ordered-path-evaluation | when: file path evaluation | provides: team ownership determination]
2. If the path contains `models` at any depth, ensure the evaluation logic prioritizes `@example/sdk-tooling` over `sdk/tests/` rules.
3. Verify that the ordered-path-evaluation correctly applies the evaluation sequence (a → b → c/d/e/f) to determine the final team label.

## Verification
- Confirm that paths with `models` are assigned to `@example/sdk-tooling` regardless of `sdk/tests/` presence.
- Ensure the reuse reference to ordered-path-evaluation strictly follows the evaluation order and condition precedence.

## Constraints / Guardrails
- Do not reimplement the evaluation logic; rely solely on ordered-path-evaluation.
- Explicitly validate `models` directory override behavior in test cases.

## Output
- A team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) determined via the ordered-path-evaluation process, with emphasis on `models` precedence.
