---
name: dependency-cu02-cu02-r20
description: |
  Prerequisite Validation for Component Installation with Core Dependency Sequence
---

# Prerequisite Validation for Component Installation

## Purpose
Validate component installation prerequisites by delegating to the core runtime→glyph→font→text→layout sequence, then submit when text_ready is achieved to avoid image voiding.

## When to Use
When text_ready is the sole required output and component installation requires the foundational dependency chain (runtime, glyph, font, text, layout).

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
[reuse skill: core-installation-prerequisites | when: prerequisite validation | provides: runtime→glyph→font→text→layout sequence]
- Confirm `text_ready` is present in `available_outputs` after core sequence execution
- Execute `submit_installation` immediately upon achieving `text_ready` to prevent unnecessary installations

## Verification
Confirm `text_ready` exists in `available_outputs` and `submit_installation` was executed without voiding the image.

## Constraints / Guardrails
- Must use core-installation-prerequisites to establish prerequisites; manual installation attempts will void the image
- Submit immediately after `text_ready` to avoid triggering untested dependencies (e.g., `screen_ready` requires unconfirmed prerequisites)
- Core sequence must be executed in full before any submission

## Output
`text_ready` achieved and installation order terminated via `submit_installation` to prevent image voiding from untested dependencies
