---
name: dependency-cu11-cu11-r14
description: |
  Skill: Print Installation Prerequisite Dependency with Shared Foundation
---

### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install only missing components** required for `print_ready` (e.g., `layout_ready`, `text_ready`, or others).  
- **Prerequisites must be met** before installing `print_ready`; missing prerequisites cause irreversible failure.  
- **Independent installations** (e.g., `install_font`, `install_glyph`) can be reordered but must complete before `print_ready`.  

## Purpose
Installs the shared runtime → glyph → font sequence as foundational prerequisites for print-ready workflows.

## When to Use
- When requiring foundational components for print workflows
- After installing the shared foundation sequence
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: foundation required | provides: runtime, glyph, font readiness]
2. [reuse skill: install_layout | when: layout required | provides: layout processing]
3. [reuse skill: install_text | when: text required | provides: text readiness]

## Verification
- Confirm runtime_ready, glyph_ready, font_ready, layout_ready, and text_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (3 units used for foundation, 1 each for layout/text)

## Constraints / Guardrails
- Must install foundation sequence before other components
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 5 work units minimum (3 for foundation, 1 each for layout/text)

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, layout_ready, and text_ready
