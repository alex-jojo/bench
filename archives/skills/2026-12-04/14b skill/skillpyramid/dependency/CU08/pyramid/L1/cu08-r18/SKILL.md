---
name: dependency-cu08-cu08-r18
description: |
  Provisional Skill: Screen Installation Prerequisites
---

# Provisional Skill: Screen Installation Prerequisites

## Purpose
Identify and install implicit prerequisites for `screen_ready` using standardized prerequisite validation and sequential dependency management.

## When to Use
When installing `screen_ready` and encountering unmet dependencies beyond `runtime_ready`, `glyph_ready`, and `font_ready`.

## Inputs / Expected Context
- `runtime_ready` (base requirement)
- `glyph_ready` and `font_ready` (partial prerequisites)
- Unlisted dependencies (e.g., `layout_ready`) inferred from installation failures

## Workflow
1. [reuse skill: prerequisite-validation-sequential-dependency-management | when: installing `screen_ready` | provides: prerequisite validation and dependency resolution]
2. Confirm `runtime_ready`, `glyph_ready`, and `font_ready` are present
3. Identify unlisted dependencies (e.g., `layout_ready`) through installation failure patterns
4. Install missing dependencies in required sequence (e.g., `layout_ready` → `screen_ready`)
5. Submit when `screen_ready` is explicitly listed in `available_outputs`

## Verification
- Confirm `screen_ready` is present in `available_outputs` after prerequisite resolution
- Ensure no image voiding occurred during dependency installation
- Validate that all implicit dependencies were resolved through the shared process

## Constraints / Guardrails
- Follow shared skill rules: no redundant installations, sequential dependency resolution
- Do not assume explicit documentation of all dependencies
- Test alternative installation orders if unlisted dependencies remain unresolved

## Output
A completed work image with `screen_ready` installed after resolving all implicit prerequisites through standardized dependency management
