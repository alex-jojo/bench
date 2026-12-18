---
name: dependency-cu11-cu11-r02
description: |
  Skill: Install Export Only After Ensuring All Required Prerequisites Are Met
---

### Skill: Install Export Only After Ensuring All Required Prerequisites Are Met  
**Supported Rules:**  
- **Dependency Check:** Before installing `export_ready`, verify that all prerequisite components (e.g., `layout_ready`, `text_ready`, or others) are installed. The failure in this case suggests a missing prerequisite, though the exact dependency is untested.  
- **Work Unit Management:** Ensure sufficient work units remain for installation attempts. In this instance, 9 work units were available when `install_export` failed, ruling out work unit exhaustion as the cause.  
- **Prerequisite Validation:** If `install_export` fails with `missing_processing_prerequisite`, recheck available outputs and install any missing components (e.g., `layout_ready`, `text_ready`) before retrying.  

**Unresolved Cases:**  
- **Unknown Dependencies:** The exact prerequisites for `export_ready` are not specified in the tool descriptions, leaving alternative explanations (e.g., missing `layout_ready` or `text_ready`) untested.  
- **Order of Operations:** While `install_glyph` and `install_font` succeeded, their relevance to `export_ready` remains unclear. Independent installations may still be reordered, but this case does not confirm validity.  

**Observations:**  
- `install_export` failed due to a prerequisite issue, not resource constraints.  
- `glyph_ready` and `font_ready` were installed but did not resolve the dependency gap.  
- The starting stock included `runtime_ready`, which may or may not be a prerequisite for `export_ready`.  

**Action Guidance:**  
Always inspect available outputs before installing `export_ready`. If `install_export` fails, prioritize installing components like `layout_ready` or `text_ready` (based on common workflows) before retrying.

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime, glyph, font required | provides: foundational components]
2. [reuse skill: inspect | when: prerequisites unknown | provides: available outputs verification]
3. If `install_export` fails with `missing_processing_prerequisite`:
   - Recheck available_outputs for `layout_ready`, `text_ready`, or other dependencies
   - Install missing components before retrying `install_export`

## Inputs / Expected Context
- Available work units (minimum 3 units required for sequence installation)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected
- `install-runtime-glyph-font-sequence` skill available

## Verification
- Confirm runtime_ready, glyph_ready, and font_ready from sequence installation
- Validate work unit consumption (3 units used for sequence)
- Ensure no image voiding through sequential installation
- Confirm `install_export` succeeds after prerequisite validation

## Constraints / Guardrails
- Must install runtime → glyph → font sequence first
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 3 work units minimum for sequence
- Cannot install export without verified prerequisites
