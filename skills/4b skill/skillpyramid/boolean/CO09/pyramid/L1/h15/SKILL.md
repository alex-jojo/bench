---
name: CO-co09-h15
description: |
  Determine team ownership for file paths using reusable path-based team assignment logic
---

# CO-co09-h15: Path-Based Team Assignment

## Purpose
A concrete implementation of path-based team assignment using a reusable capability for file path analysis

## When to Use
- When evaluating team ownership for SDK source/test files
- For paths containing directory components like payments, tests, generated, v2, models
- When file paths need structured team assignment based on directory structure

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v1/custom/models/dispatch.py")

## Workflow
1. Analyze file path structure using the reusable path-based team assignment capability
2. [reuse skill: path-based-team-assignment | when: evaluating file path | provides: team assignment based on path conditions]
3. The reusable skill evaluates conditions in strict priority order:
   a. If path starts with "sdk/src/payments/" or "sdk/tests/payments/" → @example/payments
   b. If path starts with "sdk/tests/" → @example/quality
   c. If contains "generated" directory → @example/sdk-tooling
   d. If contains "v2" directory → @example/core
   e. If contains "models" directory → @example/core
   f. If filename ends with ".py" → @example/sdk-tooling (secondary check)
4. Apply the first matching condition
5. Use default @example/core if no conditions are met

## Verification
- Test paths against all condition combinations
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
