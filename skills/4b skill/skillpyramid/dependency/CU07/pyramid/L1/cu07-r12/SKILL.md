---
name: dependency-cu07-cu07-r12
description: |
  Installs preview_ready after ensuring all prerequisite components are installed via sequential installation pattern
---

# Preview Installation

## Purpose
Installs preview_ready component after ensuring all prerequisite components are installed via sequential installation pattern

## When to Use
When installing preview_ready, ensure all prerequisite components are installed using [reuse skill: sequential-component-installation | when: installing prerequisites | provides: sequential installation sequence]

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve (preview_ready)
- [reuse skill: sequential-component-installation | when: installing prerequisites | provides: sequential installation sequence]

## Workflow
1. [reuse skill: sequential-component-installation | when: installing prerequisites | provides: sequential installation sequence]
2. Install preview_ready after all prerequisites are installed
3. Verify preview_ready is installed and available

## Verification
Check that preview_ready is installed and available, and that all prerequisite components were installed in sequence

## Constraints / Guardrails
- Must install components in exact sequence as defined by sequential-component-installation
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready

## Output
preview_ready component installed after all prerequisite components are installed in sequence
