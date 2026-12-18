---
name: dependency-cu11-cu11-r12
description: |
  Provisional Skill: Preview Installation Dependency
---

### Provisional Skill: Preview Installation Dependency  
**Supported Rules**:  
- **Prerequisite Check**: Installing `preview_ready` requires all dependent components to be installed first. Missing prerequisites (e.g., `layout_ready`, `text_ready`, or others) cause irreversible failure.  
- **Resource Management**: Each installation consumes 1 work unit. Installing unnecessary components (e.g., `glyph_ready`, `font_ready`) may deplete resources, risking failure for subsequent steps.  
- **Independent Reordering**: Legal installations (e.g., `text_ready`, `font_ready`) can be reordered, but dependencies must be resolved before `preview_ready`.  

**Observations**:  
- The trajectory failed at `install_preview` due to a **missing processing prerequisite**, confirmed by the `candidate_void` status.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (from starting stock), but these may not satisfy `preview_ready`'s dependencies.  
- The failure rules out the possibility of installing `preview_ready` without its prerequisites, even if other components are present.  

**Unresolved Cases**:  
- **Unknown Dependencies**: The exact prerequisites for `preview_ready` are not explicitly stated in the context, leaving alternative explanations (e.g., missing `layout_ready`, `print_ready`).  
- **Resource Trade-offs**: Installing non-critical components (e.g., `glyph_ready`) may indirectly affect resource availability for critical steps.  

**Preserved Alternatives**:  
- `preview_ready` might depend on components not installed (e.g., `layout_ready`, `print_ready`).  
- The failure could stem from an unlisted prerequisite (e.g., a legal installation step omitted).  

**Applicability**: This skill applies to workflows requiring `preview_ready`, emphasizing dependency validation before installation.

## Purpose  
Installs foundational components required for preview workflows while preserving dependency validation.

## When to Use  
- When requiring `preview_ready` with validated prerequisites  
- When starting with partial component installations  

## Inputs / Expected Context  
- Available work units (minimum 5 units required)  
- No pre-installed components in starting_stock  
- Legal installation order constraints must be respected  

## Workflow  
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime/glyph/font foundation required | provides: sequential runtime → glyph → font installation]  
2. [reuse skill: install_text | when: text_ready required | provides: text processing]  
3. [reuse skill: install_layout | when: layout_ready required | provides: layout processing]  

## Verification  
- Confirm runtime_ready, glyph_ready, font_ready, text_ready, and layout_ready in available_outputs  
- Ensure no image voiding through sequential installation  
- Validate work unit consumption (3 units for foundation, 1 for text, 1 for layout)  

## Constraints / Guardrails  
- Must install foundation sequence first  
- Missing any component voids the image  
- Each installation consumes 1 work unit  
- Cannot install components out of sequence  
- Requires 5 work units minimum  

## Output  
Available_outputs containing runtime_ready, glyph_ready, font_ready, text_ready, and layout_ready
