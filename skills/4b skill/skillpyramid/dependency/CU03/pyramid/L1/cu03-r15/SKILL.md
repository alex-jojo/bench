---
name: dependency-cu03-cu03-r15
description: |
  When to use dependency-cu03-cu03-r15.
---

# dependency-cu03-cu03-r15

## Purpose
Installs the raster component to achieve raster_ready, leveraging a validated installation sequence with prerequisite checks.

## When to Use
When the raster_ready output is required, and components like runtime, glyph, or font may need prior installation.

## Inputs / Expected Context
- Target output: raster_ready
- List of components to install in sequence (e.g., runtime, glyph, font, raster)
- Available outputs (from available_outputs)

## Workflow
1. [reuse skill: installation-sequence-with-prereq-validation | when: installing raster_ready | provides: validated installation sequence]
2. [submit_installation when raster_ready is confirmed]

## Verification
- Check that available_outputs includes raster_ready and all prerequisite components.
- Confirm no irreversible failures occurred during installation.

## Constraints / Guardrails
- Install components only in the sequence defined by the shared skill.
- Prerequisites must be installed before proceeding to the next step.
- Missing prerequisites void the installation and end the order.

## Output
The raster_ready output is achieved through a validated installation sequence with prerequisite checks.
