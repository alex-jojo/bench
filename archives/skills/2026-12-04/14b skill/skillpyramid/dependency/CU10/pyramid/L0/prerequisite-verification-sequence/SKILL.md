---
name: prerequisite-verification-sequence
description: |
  Verify required outputs and dependencies before installing a target component
---

# Prerequisite Verification Sequence

## Purpose
Check available_outputs for required components, ensure installation order compliance, and avoid voiding the image through redundant or missing dependencies

## When to Use
Before installing any component to confirm prerequisites are met and no conflicts exist

## Inputs / Expected Context
- available_outputs list
- Target component to install
- Starting_stock state
- Remaining work units

## Workflow
1. Use inspect tool to read available_outputs and remaining resources
2. [reuse skill: prerequisite-verification-sequence | when: checking installation readiness | provides: confirmed prerequisite status]
3. Check if all required prerequisites for target component are present
4. Validate installation order compliance with component dependencies
5. Confirm no redundant installations of already-ready components
6. Ensure sufficient work units remain for installation

## Verification
Confirm all prerequisites are met in available_outputs without triggering image voiding conditions

## Constraints / Guardrails
- Never reuse outputs without first inspecting their availability
- Avoid installing components with unmet prerequisites
- Do not install components already present in available_outputs
- Ensure work units are available before attempting installation

## Output
Confirmed readiness of all required prerequisites for target component installation
