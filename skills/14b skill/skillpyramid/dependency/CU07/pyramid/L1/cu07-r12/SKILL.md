---
name: dependency-cu07-cu07-r12
description: |
  Analyze prerequisites for preview_ready installation with sequence validation
---

# Preview Installation Dependency Analysis

## Purpose
Identify missing prerequisites for preview_ready installation while leveraging component-installation-sequence-management for sequence validation

## When to Use
When troubleshooting failed preview_ready installations with "missing_processing_prerequisite" errors after partial component installation

## Inputs / Expected Context
- Failed preview_ready installation attempt
- Available_outputs showing partially installed components (e.g., glyph_ready, font_ready, text_ready)
- Starting stock with runtime_ready but no other components
- Error logs indicating prerequisite failures

## Workflow
1. [reuse skill: component-installation-sequence-management | when: analyzing installation failure | provides: validated installation sequence]
2. Check available_outputs for installed components (glyph, font, text)
3. Identify missing prerequisites through error analysis (layout_ready likely required)
4. Test sequence validity by verifying runtime_ready → glyph → font → text → layout → preview
5. Document unmet dependencies in verification section

## Verification
Confirm layout_ready is required for preview_ready through error pattern analysis and sequence validation

## Constraints / Guardrails
- Cannot assume layout_ready is sufficient without explicit validation
- Must maintain focus on preview_ready-specific dependencies
- Cannot override sequence management rules from shared skill

## Output
Documented prerequisite requirements for preview_ready installation with validated sequence constraints
