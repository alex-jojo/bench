---
name: dependency-cu07-cu07-r16
description: |
  Raster Installation Dependency with Sequence Management
---

# Raster Installation Dependency with Sequence Management

## Purpose
Ensure Raster component installation follows validated sequence rules while maintaining dependency constraints for raster_ready

## When to Use
When installing Raster component with strict prerequisite validation requirements

## Inputs / Expected Context
- Starting stock with pre-existing components (e.g., runtime_ready)
- Available_outputs list showing current state
- Required_output target (raster_ready)
- Remaining work units

## Workflow
1. [reuse skill: component-installation-sequence-management | when: prerequisite validation needed | provides: validated installation sequence]
2. Verify installation sequence specifically for Raster component
3. Confirm no unrelated components (Glyph, Font, PDF) are included in sequence
4. Execute validated sequence through reuse reference
5. [reuse skill: submit_installation | when: raster_ready confirmed | provides: task completion]

## Verification
Confirm raster_ready is in available_outputs and no image voiding occurred during sequence execution. Ensure unrelated components were not installed.

## Constraints / Guardrails
- Cannot install unrelated components (Glyph, Font, PDF) during Raster installation sequence
- Must use validated sequence management for Raster installation
- Cannot proceed with PDF installation if raster_ready is unmet
- Must submit only when raster_ready is confirmed

## Output
Raster component installed with validated sequence management and prerequisite validation, achieving raster_ready
