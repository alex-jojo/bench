---
name: CO-co05-h06
description: |
  **Provisional Skill for This Instance**
---

**Provisional Skill for This Instance**  
Delegates to the hierarchical-path-evaluation skill to determine team ownership based on prioritized directory checks and file attributes.  

**Evidence**  
- Trajectory H06: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments` via the shared evaluation framework.  
- Condition **a** (payments directories) overrides other conditions like `v2`/`generated`/`models` as defined in the shared skill.  

**Guidance**  
Use the hierarchical-path-evaluation skill to apply the prioritized rule set: payments > generated/v2/models > test paths > default labels.  

[reuse skill: hierarchical-path-evaluation | when: evaluating file paths for team assignment | provides: prioritized team label determination]

# Provisional Skill for This Instance

## Purpose
Delegate team ownership determination to the hierarchical-path-evaluation skill using its prioritized directory and file attribute analysis.

## When to Use
When evaluating file paths to assign ownership to teams like @example/payments, @example/sdk-tooling, @example/core, or @example/quality.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
1. **Delegate to Shared Skill**: Use the hierarchical-path-evaluation skill to evaluate the path according to its prioritized rules:
   - Payments directories (`sdk/src/payments/` or `sdk/tests/payments/`) take precedence.
   - Generated/v2/models directories are evaluated next.
   - Test paths (`sdk/tests/`) are considered after payments.
   - Default labels are applied if no other conditions match.

## Verification
- Confirm that the shared skill's prioritization rules are followed (e.g., `payments` directories override `generated`/`models`).
- Validate that the final team assignment matches the expected outcome based on the path.

## Constraints / Guardrails
- The shared skill's prioritization order must be respected.
- File extensions (e.g., `.py`) are evaluated only if no higher-priority conditions apply.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical-path-evaluation skill.
