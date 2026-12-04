---
name: dependency-cu08-cu08-r11
description: |
  Provisional Skill: Preview Installation Dependency Chain (Delegates to Prerequisite Validation)
---

# Preview Installation Dependency Chain

## Purpose
Delegate preview installation workflow to prerequisite validation and sequential dependency management for reliable component installation.

## When to Use
When installing `preview_ready` as the sole required output, with no prior components preloaded in the image.

## Inputs / Expected Context
- Starting image with no preloaded components
- Target output: `preview_ready`
- Available installation tools for component dependencies

## Workflow
[reuse skill: prerequisite-validation-sequential-dependency-management | when: installing preview_ready | provides: validated dependency chain]
1. Use the shared prerequisite validation process to automatically determine required dependencies
2. Install missing prerequisites in correct sequence (runtime → glyph → font → text → screen)
3. Submit when `preview_ready` is explicitly listed in available_outputs

## Verification
- Confirm `preview_ready` is present in available_outputs
- Ensure no redundant installations occurred
- Validate image integrity through submission

## Constraints / Guardrails
- Must follow shared dependency management rules
- Cannot install components out of sequence
- Must submit immediately after achieving target output

## Output
Completed work image with `preview_ready` installed through validated dependency chain
