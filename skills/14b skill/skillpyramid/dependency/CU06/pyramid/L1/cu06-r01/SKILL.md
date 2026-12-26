---
name: dependency-cu06-cu06-r01
description: |
  Export dependency sequence via shared validation chain
---

# Export Dependency Sequence

## Purpose
Delegate prerequisite validation and sequential installation for export_ready using the shared dependency chain process

## When to Use
When installing export_ready and needing to ensure all required dependencies (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence

## Inputs / Expected Context
- Target component export_ready
- Current available_outputs from the work image
- starting_stock containing pre-installed components

## Workflow
1. [reuse skill: validate-and-install-dependency-chain | when: target component is export_ready | provides: prerequisite validation and sequential installation]
2. Confirm export_ready is present in available_outputs after delegation

## Verification
- The shared dependency chain ensures all prerequisites are installed in sequence before targeting export_ready
- Submission occurs automatically when export_ready is ready, per the shared skill's constraints

## Constraints / Guardrails
- Relies entirely on the shared skill's dependency validation logic
- If the shared skill's sequence changes, this skill's behavior will adapt accordingly
- Always verify dependencies in new contexts

## Output
A work image where export_ready is installed with all required prerequisites validated and sequentially installed via the shared dependency chain process
