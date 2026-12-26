---
name: dependency-cu02-cu02-r09
description: |
  PDF Installation with Core Prerequisite Reuse
---

# PDF Installation Dependency Chain

## Purpose
Install PDF component after ensuring foundational runtime → glyph → font → text → layout dependencies are met via shared prerequisite sequence

## When to Use
When installing PDF component requiring the core installation sequence as a prerequisite

## Inputs / Expected Context
- Starting stock with no pre-installed components (starting_stock empty)
- No existing outputs in available_outputs for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: installing pdf | provides: runtime → glyph → font → text → layout sequence]
2. Execute `install_pdf` → produces `pdf_ready`

## Verification
Confirm `pdf_ready` is present in available_outputs after executing the core prerequisite sequence and `install_pdf`

## Constraints / Guardrails
- Core prerequisite sequence must complete successfully before attempting `install_pdf`
- Reinstalling any component from the core sequence will void the image
- Submission requires zero work units and ends the order

## Output
`pdf_ready` achieved via core prerequisite sequence completion and successful `install_pdf` execution
