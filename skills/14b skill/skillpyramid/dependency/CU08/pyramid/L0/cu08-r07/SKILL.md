---
name: dependency-cu08-cu08-r07
description: |
  Provisional Skill: Layout Installation Sequence
---

### Provisional Skill: Layout Installation Sequence

**Established Rules:**  
- Installing `Runtime`, `Glyph`, `Font`, `Text`, and `Layout` in sequence successfully delivers `layout_ready` without voiding the image.  
- Each installation step consumes 1 work unit and reduces remaining calls by 1.  
- Submission (`submit_installation`) is valid only when `layout_ready` is present in `available_outputs`.  

**Applicability:**  
- The observed sequence implies that `Runtime` may be a foundational prerequisite (installed first), followed by `Glyph`, `Font`, and `Text` as intermediate dependencies for `Layout`.  
- All components are supplier-locked and single-use; reusing or reinstalling voids the image.  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative sequences (e.g., installing `Layout` directly without prior steps) might also succeed if dependencies are not strictly enforced.  
- **Evidence-Ruled-Out:** Installing `Layout` before `Runtime`, `Glyph`, `Font`, or `Text` would likely fail due to missing prerequisites (implied by the irreversible failure rule and the success of the observed sequence).  

**Preserved Alternatives:**  
- Independent installations (e.g., skipping `Glyph` or `Text`) might still succeed if they are not actual prerequisites, but this remains untested.  
- The exact dependency graph between components is not fully specified by the evidence.
