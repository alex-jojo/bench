---
name: sequential-component-installation
description: |
  A reusable atomic capability for installing components in a specific order to satisfy required output dependencies.
---

# Sequential Component Installation

## Purpose
Provide a standardized sequence for installing components in a required order to ensure all prerequisites are met for a target output.

## When to Use
When a work order requires installing components in a specific dependency chain to achieve a required output.

## Inputs / Expected Context
- A target output that depends on a sequence of components
- The list of components required to be installed in order
- Available outputs from the current image

## Workflow
1. Install the first component in the sequence (e.g., runtime)
2. Verify the first component is ready
3. Install the next component in the sequence (e.g., glyph)
4. Repeat until all components in the sequence are installed
5. Confirm the final component is ready
6. Submit the work order when all required outputs are achieved

## Verification
- All components in the sequence must be installed in the specified order
- The final component in the sequence must be ready
- The required output must be present in available_outputs

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the required output dependencies
