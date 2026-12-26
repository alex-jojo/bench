---
name: dependency-cu10-cu10-r02
description: |
  Export Dependency Resolution with Prerequisite Verification
---

# Export Dependency Resolution with Prerequisite Verification

## Purpose
Resolve unmet prerequisites for export_ready installation by verifying dependencies through a shared verification sequence

## When to Use
When installing export_ready after glyph_ready and font_ready, but facing missing_processing_prerequisite errors

## Inputs / Expected Context
- Available_outputs containing glyph_ready and font_ready
- runtime_ready in starting_stock
- Failed install_export attempt with prerequisite error
- Remaining work units for verification and installation

## Workflow
1. Use inspect tool to read available_outputs and remaining resources
2. [reuse skill: prerequisite-verification-sequence | when: before installing export_ready | provides: confirmed prerequisite readiness]
3. If verification succeeds, proceed with install_export
4. If verification fails, test additional components or re-evaluate installation order

## Verification
Confirm prerequisite-verification-sequence confirms all requirements are met before attempting export_ready installation

## Constraints / Guardrails
- Use prerequisite-verification-sequence to check dependencies before any installation attempt
- Never install export_ready without confirmed prerequisite readiness
- Avoid redundant installations of already-ready components
- Ensure work units are available before attempting installation

## Output
Resolved export_ready installation prerequisites through shared verification sequence
