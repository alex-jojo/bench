---
name: dependency-cu03-cu03-r15
description: |
  Install raster component with prerequisite dependency management
---

# Raster Installation with Dependency Management

## Purpose
Install the `raster_ready` component while ensuring all required prerequisites are validated through shared dependency management

## When to Use
When the required output is `raster_ready` and starting_stock contains no pre-installed components

## Inputs / Expected Context
Available outputs from starting_stock, episode_completed_operations, and required_output specifications

## Workflow
1. [reuse skill: prerequisite-dependency-management | when: managing raster dependencies | provides: validated prerequisites]
2. Install raster component using `install_raster` when all prerequisites are confirmed
3. Submit when `raster_ready` is confirmed in available_outputs

## Verification
Confirm `raster_ready` is present in available_outputs without image voiding

## Constraints / Guardrails
- Only install `raster_ready` after prerequisite validation
- Do not manually install components already handled by dependency management
- Submit immediately when required output is achieved

## Output
Valid work image with `raster_ready` installed and all dependencies satisfied
