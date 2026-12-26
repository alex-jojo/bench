---
name: dependency-cu10-cu10-r16
description: |
  Raster Installation with Prerequisite Verification
---

# Raster Installation with Prerequisite Verification

## Purpose
Install the Raster component after verifying all prerequisites through a shared verification sequence

## When to Use
When installing Raster component to achieve raster_ready, ensuring all dependencies are met

## Inputs / Expected Context
- available_outputs list containing runtime_ready
- Target component: Raster
- Starting_stock state with runtime_ready
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-verification-sequence | when: installing Raster | provides: prerequisite validation]
2. Execute install_raster command if verification confirms readiness
3. Confirm raster_ready in available_outputs

## Verification
Ensure prerequisite-verification-sequence confirms:
- runtime_ready is present
- No conflicting components installed
- Sufficient work units available
- Raster installation order compliance

## Constraints / Guardrails
- Must use prerequisite-verification-sequence before installation
- Cannot install Raster if verification fails
- Must avoid redundant component installations
- Must respect single-use installation rules

## Output
raster_ready state achieved through verified installation sequence
