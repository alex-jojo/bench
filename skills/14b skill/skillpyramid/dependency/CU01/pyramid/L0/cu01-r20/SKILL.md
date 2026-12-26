---
name: dependency-cu01-cu01-r20
description: |
  Provisional Skill: Text Installation Prerequisites and Submission Timing
---

### Provisional Skill: Text Installation Prerequisites and Submission Timing

**Supported Rules:**
- To achieve `text_ready`, install the `text` component **after** ensuring `runtime_ready` is present (already supplied in starting_stock).
- Installing `font` and `glyph` before `text` may be optional or preparatory, but they did not block `text` installation in this case.
- **Do not install unrelated components** (e.g., `pdf`) unless explicitly required for the target output. Such installations risk voiding the image due to unmet prerequisites.

**Applicability:**
- This applies to work orders targeting `text_ready` where `runtime_ready` is already available.
- Submission should occur **immediately after** `text_ready` is achieved (e.g., after Step 3 in the trajectory) to avoid unnecessary actions that could trigger irreversible failures.

**Unresolved Cases:**
- It is unclear whether `font` and `glyph` are actual prerequisites for `text` or if their installation was coincidental. The evidence does not confirm a dependency chain between them.
- The failure in Step 4 (installing `pdf`) was unrelated to the target output and likely a result of an incorrect assumption about required components.

**Alternative Explanations:**
- The `font` and `glyph` installations might have been redundant but harmless in this case.
- The installer may have misunderstood the required output, leading to an unnecessary `pdf` installation.
