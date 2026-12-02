---
name: dependency-cu07-cu07-r20
description: |
  Skill: Text Installation Dependency Chain
---

### Skill: Text Installation Dependency Chain  
**Supported Rules**:  
1. **Dependency Order**: `font_ready` and `glyph_ready` must be installed before `text_ready` (observed in steps 1–3).  
2. **Prerequisite Enforcement**: Installing a component with missing prerequisites (e.g., `print` in step 4) voids the image and ends the order (confirmed by the irreversible failure).  
3. **Independent Installations**: Components like `print` are optional and unrelated to the target output (`text_ready`), but their installation risks voiding progress.  

**Applicability**:  
- Valid for workflows requiring `text_ready` as the sole output.  
- Applicable when starting stock includes `runtime_ready` (as in this case).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `print` be a prerequisite for `text` in alternate scenarios? The evidence rules this out here, but other workflows might differ.  
- **Alternative Explanation**: The failure in step 4 might stem from resource limits (e.g., work units) rather than prerequisites, though the observed outcome explicitly cites a missing prerequisite.  

**Key Observations**:  
- `text_ready` was achieved after `font` and `glyph` installations.  
- Attempting to install `print` post-`text` caused a void, highlighting the risk of unnecessary steps.  

**Action Guidance**:  
Install dependencies in the order `glyph → font → text` to ensure success. Avoid installing unrelated components unless explicitly required by the target output.

## Workflow  
1. [reuse skill: runtime-glyph-installation | when: runtime_ready required | provides: runtime_ready, glyph_ready]  
2. Install `font_ready` using `install_font`.  
3. Install `text_ready` using `install_text`.  

## Verification  
- Confirm `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` are all present in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  

## Constraints / Guardrails  
- This sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies.  
- Installing `glyph_ready` without `runtime_ready` voids the image (per observed failures).  
- Do not reorder steps; the shared `runtime → glyph` sequence must precede `font` and `text` installations.
