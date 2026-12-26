---
name: dependency-cu10-cu10-r04
description: |
  Font Installation Prerequisite Verification with Delegation
---

# Font Installation Prerequisite Verification

## Purpose
Confirm `runtime_ready` is present before installing `font_ready` using a standardized verification sequence

## When to Use
Before executing `install_font` to ensure runtime dependencies are satisfied

## Inputs / Expected Context
- available_outputs list
- Target component: `font_ready`
- Starting_stock state
- Remaining work units

## Workflow
[reuse skill: prerequisite-verification-sequence | when: before installing font | provides: confirms runtime_ready prerequisite]
1. Delegate prerequisite verification to shared sequence
2. If verification succeeds, proceed with `install_font`

## Verification
Confirm `runtime_ready` is present in available_outputs without triggering image voiding conditions

## Constraints / Guardrails
- Never install `font_ready` without first verifying `runtime_ready`
- Avoid redundant installation of already-ready components
- Ensure work units are available before attempting installation
- Single trajectory cannot establish universal dependency rules - further testing required

## Output
Confirmed readiness of `runtime_ready` prerequisite for `font_ready` installation
