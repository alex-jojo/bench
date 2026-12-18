---
name: dependency-cu11-cu11-r10
description: |
  Skill: PDF Installation Prerequisites with Sequential Foundation
---

### Skill: PDF Installation Prerequisites with Sequential Foundation  
**Supported Rules**:  
- **Dependency Check**: Installing `pdf_ready` requires the sequential installation of `runtime_ready`, `glyph_ready`, and `font_ready` before attempting `pdf_ready`.  
- **Order Sensitivity**: The sequence of installation must follow runtime → glyph → font as foundational prerequisites.  
- **Resource Availability**: Installing `pdf_ready` consumes a work unit, so ensure 3 work units are available for the foundational sequence.  

**Applicability**:  
- Valid when `pdf_ready` fails due to missing foundational components (`runtime_ready`, `glyph_ready`, `font_ready`).  
- Irrelevant if `pdf_ready` is installed without prerequisites, but this scenario rules out such a possibility.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `pdf_ready` depend on components not listed in the tools (e.g., `layout_ready` or `text_ready`)? The evidence does not confirm or deny this.  
- **Alternative Explanation**: The failure might stem from a missing prerequisite not directly tied to the installed components (`font_ready`, `glyph_ready`, `runtime_ready`), requiring further inspection.  

**Observations**:  
- The trajectory shows `install_pdf` failed with `missing_processing_prerequisite` after installing `font_ready` and `glyph_ready`, but not `runtime_ready`.  
- The `inspect` step confirmed available outputs but did not identify missing dependencies, suggesting the rules do not explicitly mandate these components.  

**Note**: This case does not establish a universal rule for `pdf_ready` dependencies but highlights the necessity of verifying prerequisites before installation.

## Purpose
Installs foundational components required for `pdf_ready`, including runtime, glyph, and font in sequence.

## When to Use
- When requiring foundational components for `pdf_ready` workflows
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime required | provides: runtime → glyph → font foundation]
2. [install_pdf | when: pdf required | provides: pdf readiness]

## Verification
- Confirm runtime_ready, glyph_ready, font_ready, and pdf_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (3 units used for foundation, 1 unit for pdf_ready)

## Constraints / Guardrails
- Must install runtime → glyph → font sequence before pdf_ready
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 4 work units minimum (3 for foundation, 1 for pdf_ready)

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, and pdf_ready
