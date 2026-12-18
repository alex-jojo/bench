---
name: dependency-cu11-cu11-r17
description: |
  Sequential Component Installation with Resource Management using shared foundation skill
---

### Provisional Skill: Sequential Component Installation with Resource Management  
**Supported Rules:**  
1. **Installation Order:** Components must be installed in a sequence that ensures prerequisites are met before subsequent steps. For example, `runtime_ready` was installed first, followed by `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and finally `screen_ready`. This suggests dependencies where earlier components (e.g., `runtime`) enable later ones (e.g., `screen`).  
2. **Resource Consumption:** Each installation step costs 1 work unit and 1 call. The trajectory used 6 work units (initial 11 → final 5) and 7 calls (initial 13 → final 6). Monitor remaining resources to avoid premature exhaustion.  
3. **Submission Condition:** Submit only when all required outputs (e.g., `screen_ready`) are in `available_outputs`. The trajectory validated this by checking `screen_ready` was present before submission.  

**Unresolved Cases:**  
- **Alternative Sequences:** The observed order may not be the only valid path. For instance, `layout_ready` or `pdf_ready` could potentially be installed later if dependencies allow.  
- **Prerequisite Ambiguity:** The trajectory assumes `screen_ready` depends on prior components (e.g., `layout`, `font`), but no explicit rules define these dependencies. Future tasks may require inspecting `available_outputs` to infer implicit dependencies.  

**Evidence Rules Out:**  
- Installing components out of order (e.g., `screen_ready` before `runtime_ready`) would void the image, as seen in the context's "installation with missing prerequisite" failure.  

**Preserved Alternatives:**  
- If starting_stock includes pre-installed components (e.g., `font_ready`), skip redundant installations.  
- If work units are limited, prioritize critical components (e.g., `runtime`) early to avoid premature failure.  

This skill applies to tasks requiring sequential installation of supplier-locked components, with emphasis on resource tracking and validation of final outputs.

## Purpose
Installs foundational components for higher-level workflows using a shared atomic sequence.

## When to Use
- When requiring foundational components for export, font, layout, preview, print, raster, screen, or text workflows
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: foundation required | provides: runtime → glyph → font sequence]
2. Install layout_ready
3. Install pdf_ready
4. Install screen_ready

## Verification
- Confirm runtime_ready, glyph_ready, and font_ready in available_outputs
- Ensure no image voiding through sequential installation
- Validate work unit consumption (3 units used for foundation, additional units for subsequent components)

## Constraints / Guardrails
- Must install foundation sequence in exact order (runtime → glyph → font)
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 3 work units minimum for foundation sequence

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, layout_ready, pdf_ready, and screen_ready
