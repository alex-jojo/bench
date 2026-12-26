---
name: dependency-cu07-cu07-r05
description: |
  Verify Glyph installation dependency on Runtime using sequence management
---

# Glyph Installation Dependency on Runtime

## Purpose
Ensure Glyph component installation only occurs after Runtime is validated and available through sequence management

## When to Use
When installing Glyph component and needing to confirm Runtime is already present in available_outputs

## Inputs / Expected Context
- Starting stock with runtime_ready
- Available_outputs list showing current state
- Required_output target: glyph_ready
- Remaining work units

## Workflow
1. [reuse skill: component-installation-sequence-management | when: managing Glyph installation | provides: validated installation sequence]
   - With required_output: glyph_ready
   - With prerequisite: runtime_ready
   - Using install_runtime → install_glyph sequence

## Verification
Confirm glyph_ready is in available_outputs and runtime_ready was installed first

## Constraints / Guardrails
- Cannot install Glyph without first validating Runtime is available
- Cannot reinstall Runtime if already in available_outputs
- Must use sequence management to avoid image voiding

## Output
Glyph component installed with validated Runtime prerequisite through sequence management
