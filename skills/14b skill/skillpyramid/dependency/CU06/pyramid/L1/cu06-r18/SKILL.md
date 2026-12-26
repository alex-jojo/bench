---
name: dependency-cu06-cu06-r18
description: |
  Delegate to validate-and-install-dependency-chain for Screen component installation
---

# Screen Installation with Shared Dependency Validation

## Purpose
Install the Screen component by delegating prerequisite validation and sequential installation to the shared `validate-and-install-dependency-chain` skill.

## When to Use
When installing the Screen component (`install_screen`) and needing to ensure all prerequisite dependencies are met in the correct order via a shared validation process.

## Inputs / Expected Context
- Target component: `screen_ready`
- Current `available_outputs` from the work image
- `starting_stock` containing pre-installed components (e.g., `runtime_ready`)

## Workflow
1. [reuse skill: validate-and-install-dependency-chain | when: installing screen_ready | provides: prerequisite validation]
2. Submit installation only when `screen_ready` is explicitly ready in `available_outputs`

## Verification
- Confirm `screen_ready` is present in `available_outputs` after dependency validation
- Ensure no intermediate steps trigger "missing_processing_prerequisite" errors
- Validate submission occurs only after the target component is explicitly ready

## Constraints / Guardrails
- Do not attempt to install `screen_ready` without first validating dependencies through the shared process
- Avoid redundant installations of already-present components
- Submit immediately after achieving `screen_ready` to prevent unnecessary actions

## Output
A work image where `screen_ready` is installed with all required prerequisites validated and sequentially installed through the shared dependency validation process.
