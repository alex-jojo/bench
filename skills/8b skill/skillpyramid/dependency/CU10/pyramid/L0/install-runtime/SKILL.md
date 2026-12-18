---
name: install-runtime
description: |
  Installs the locked Runtime component, producing runtime_ready
---

# Install Runtime Component

## Purpose
Installs the Runtime component to provide the `runtime_ready` output required as a prerequisite for multiple components.

## When to Use
Use this skill when `runtime_ready` is a prerequisite for installing components like `export_ready`, `glyph_ready`, `preview_ready`, or `screen_ready`.

## Inputs / Expected Context
- No specific inputs required beyond the initial image state.
- Assumes no pre-installed `runtime_ready` in starting_stock.

## Workflow
1. [reuse skill: install-runtime | when: runtime installation required | provides: runtime_ready]
2. Call `install_runtime` to install the locked Runtime component.
3. Confirm `runtime_ready` is added to available_outputs.

## Verification
Check that `runtime_ready` appears in `available_outputs` after installation.

## Constraints / Guardrails
- Single-use: Installing `runtime` with missing prerequisites voids the image.
- No work units consumed during installation.

## Output
Provides `runtime_ready` as a prerequisite for subsequent component installations.
