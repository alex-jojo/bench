---
name: dependency-cu03-cu03-r16
description: |
  Raster Installation Prerequisites with dependency validation
---

# Raster Installation Prerequisites

## Purpose
Ensure sequential installation of glyph, font, text, and layout components as prerequisites for raster_ready using shared dependency management

## When to Use
When installing raster component and needing to validate prerequisite dependencies

## Inputs / Expected Context
- Available outputs from starting_stock
- Episode_completed_operations history
- Required_output specifications
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-dependency-management | when: managing component dependencies | provides: sequential installation validation] to validate and install glyph, font, text, and layout in required sequence
2. Confirm prerequisite components are installed successfully
3. Submit when raster_ready is confirmed in available_outputs

## Verification
Confirm raster_ready is present with no image voiding and all prerequisites installed through shared dependency validation

## Constraints / Guardrails
- Only install components explicitly required for raster_ready
- Never install preview or other unrelated components
- Submit immediately when raster_ready is achieved
- With no work units left, installation has no effect

## Output
Valid work image with raster_ready and all required prerequisites installed through shared dependency management
