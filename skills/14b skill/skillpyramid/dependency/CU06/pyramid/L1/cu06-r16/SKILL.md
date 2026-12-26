---
name: dependency-cu06-cu06-r16
description: |
  Raster Installation with Dependency Chain Validation via Shared Operation
---

# Raster Installation with Dependency Chain Validation

## Purpose
Install the Raster component after validating and sequentially installing its prerequisites using a shared dependency validation operation.

## When to Use
When installing the Raster component (`raster_ready`) and needing to ensure all prerequisite components are validated and installed in the correct sequence.

## Inputs / Expected Context
- Target component: `raster_ready`
- Current `available_outputs` from the work image
- `starting_stock` containing pre-installed components

## Workflow
1. [reuse skill: validate-and-install-dependency-chain | when: target is raster_ready | provides: prerequisite validation and sequential installation]
2. If prerequisite validation succeeds, execute `install_raster` to achieve `raster_ready`.
3. Submit only when `raster_ready` is explicitly achieved through this sequence.

## Verification
- Confirm `validate-and-install-dependency-chain` successfully validates prerequisites before attempting `install_raster`.
- Ensure no intermediate steps trigger "missing_processing_prerequisite" errors during dependency validation.
- Validate submission occurs only after `raster_ready` is explicitly ready.

## Constraints / Guardrails
- Do not bypass the shared dependency validation operation for raster installation.
- Avoid redundant installations of already-present components through the shared skill.
- Submit immediately after achieving `raster_ready` to prevent unnecessary actions.

## Output
A work image where `raster_ready` is achieved through prerequisite validation and sequential installation via the shared dependency chain operation.
