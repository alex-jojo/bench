---
name: dependency-cu02-cu02-r02
description: |
  Export Prerequisite Dependency with Reused Installation Sequence
---

# Export Prerequisite Dependency

## Purpose
Install export_ready by delegating foundational component installation to a shared prerequisite sequence and verifying layout_ready as a critical dependency.

## When to Use
When preparing to install export_ready, ensuring the core runtime→glyph→font→text→layout dependency chain is complete.

## Inputs / Expected Context
- Starting stock with no pre-installed components
- No existing outputs for runtime, glyph, font, text, or layout in available_outputs

## Workflow
1. [reuse skill: core-installation-prerequisites | when: installing export | provides: runtime→glyph→font→text→layout sequence]
2. Install `install_export` → produces `export_ready`

## Verification
Confirm `export_ready` is present in available_outputs after execution

## Constraints / Guardrails
- Relies on core-installation-prerequisites to ensure layout_ready is available
- Avoid manual installation of individual components in the prerequisite sequence
- Submit only when export_ready is confirmed

## Output
`export_ready` installed with all foundational dependencies satisfied through the shared prerequisite sequence
