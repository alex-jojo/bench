---
name: dependency-cu03-cu03-r14
description: |
  Print Installation Dependency Chain using shared dependency management
---

# Print Installation Dependency Chain

## Purpose
Achieve `print_ready` by sequentially installing glyph, font, raster, and print components while delegating dependency validation to shared management

## When to Use
When installing print capabilities with known prerequisite dependencies, delegating sequential validation to shared dependency management

## Inputs / Expected Context
- `runtime_ready` (already present in starting_stock)
- Required output: `print_ready`
- Available outputs from starting_stock and episode_completed_operations

## Workflow
1. [reuse skill: prerequisite-dependency-management | when: managing print dependencies | provides: sequential installation with dependency checks]
2. Confirm `print_ready` is present in available_outputs after dependency management completes
3. Submit immediately after verification

## Verification
Confirm `print_ready` is present without image voiding, and no untested dependencies were installed

## Constraints / Guardrails
- Only install components in the sequence: glyph → font → raster → print
- Do not install unrelated components like `pdf` after submission
- Rely on shared dependency management to prevent image voiding

## Output
Valid work image with `print_ready` achieved through sequential dependency installation
