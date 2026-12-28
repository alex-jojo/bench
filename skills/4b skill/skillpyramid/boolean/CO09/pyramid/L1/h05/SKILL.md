---
name: CO-co09-h05
description: |
  Concrete implementation of path-based team assignment for SDK source files, delegating to the shared reusable capability
---

# CO-co09-h05: SDK Source File Team Assignment

## Purpose
A concrete implementation of path-based team assignment for SDK source files, leveraging a shared reusable capability.

## When to Use
- When assigning team ownership for SDK source files
- For file paths in sdk/src/ directories
- When evaluating versioned directories like v2

## Inputs / Expected Context
- File path string (e.g., "sdk/src/orders/v2/custom/codecs/dispatch_codec.py")

## Workflow
[reuse skill: path-based-team-assignment | when: "file path in sdk/src/" | provides: "team assignment based on path conditions"]

## Verification
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Test paths against all condition combinations

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
