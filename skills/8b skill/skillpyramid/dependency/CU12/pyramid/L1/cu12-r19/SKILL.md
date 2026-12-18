---
name: dependency-cu12-cu12-r19
description: |
  Sequential Dependency Installation for Target Output with Glyph Reuse
---

### Provisional Skill: Sequential Dependency Installation for Target Output with Glyph Reuse  
**Supported Rules:**  
- **Dependency Chain:** Install components required for the target output (`text_ready`) in the order of their dependencies. Observed sequence: `runtime` → `glyph` → `font` → `text`.  
- **Prerequisite Validation:** Install only missing components; avoid redundant or premature installations. Each step in the trajectory added a new output to `available_outputs`, confirming no prior installations were skipped.  
- **Submission Condition:** Submit only when all required outputs (`text_ready`) are ready, as evidenced by the final `submit_installation` step succeeding with `text_ready` in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Dependency Orders:** The trajectory assumes a specific sequence, but the rules do not explicitly define dependency hierarchies. Other orders (e.g., `font` before `glyph`) might also work if dependencies are met.  
- **Untested Possibility:** Could `text_ready` be installed without `runtime`, `glyph`, or `font`? The evidence rules out this possibility, as the trajectory’s success relied on installing these components first.  

**Observations:**  
- Each installation step increased `process_score` and added outputs to `available_outputs`, confirming valid operations.  
- The final submission succeeded with `text_ready` as the sole required output, validating the sequence.  

**Applicability:**  
This skill applies to work orders requiring a specific output (`text_ready`) where dependencies must be installed sequentially. It does not generalize to all components but provides a framework for resolving dependency chains in similar tasks.

## Workflow
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Install `font_ready` using `install_font`.  
4. Install `text_ready` using `install_text`.  
5. Submit the installation with `submit_installation` when all required outputs are ready.  

## Constraints / Guardrails
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill assumes the sequence `runtime` → `glyph` → `font` → `text` for `text_ready`.  
- Reuse of `install-glyph` must occur before installing `font_ready` or `text_ready`.
