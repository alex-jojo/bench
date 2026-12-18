---
name: dependency-cu04-cu04-r06
description: |
  Installs glyph_ready using shared runtime-glyph sequence
---

### Provisional Skill: Glyph Installation Dependency  
**Supported Rule**: Installing `glyph_ready` requires `runtime_ready` (already supplied in starting_stock). This was confirmed by the successful installation of `glyph_ready` in step 1 without additional prerequisites.  
**Applicability**: Valid when `runtime_ready` is present and no conflicting components are installed afterward.  
**Unresolved Case**: The failure in step 5 (installing `print_ready`) may depend on unstated prerequisites (e.g., `layout_ready` or `export_ready`), but this does not invalidate the glyph installation.  
**Evidence Rules Out**: The glyph installation itself was not the cause of the task failure.  
**Alternative Explanation**: The Print failure could stem from a separate unmet dependency, unrelated to the Glyph installation sequence.

### Purpose
Installs `glyph_ready` using a reusable sequence that ensures `runtime_ready` is installed first.

### When to Use
When `glyph_ready` installation requires `runtime_ready` as a prerequisite.

### Inputs / Expected Context
Available outputs must include `runtime_ready` (supplied in starting_stock) or be installable from starting_stock.

### Workflow
1. [reuse skill: install-runtime-glyph | when: runtime_ready is present | provides: glyph_ready]

### Verification
Confirm `glyph_ready` is available in available_outputs.

### Constraints / Guardrails
- Must ensure `runtime_ready` is present before calling this skill.
- Installing `glyph_ready` without `runtime_ready` voids the image.
- Only install if `runtime_ready` is met to avoid voiding the image.

### Output
`glyph_ready` installed, ready to proceed with dependent tasks.
