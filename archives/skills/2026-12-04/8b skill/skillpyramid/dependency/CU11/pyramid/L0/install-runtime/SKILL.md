---
name: install-runtime
description: |
  Installs the runtime component, a prerequisite for multiple other components.
---

### Purpose
Provide runtime readiness for dependent components like font, glyph, layout, and others.

### When to Use
Before installing components that require `runtime_ready` as a prerequisite, such as `font_ready`, `glyph_ready`, `layout_ready`, `preview_ready`, `print_ready`, and `text_ready`.

### Inputs / Expected Context
No specific inputs required. The installation is standalone and does not depend on other components (except those explicitly listed in prerequisites).

### Workflow
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime readiness]
2. Use the `install_runtime` tool to install the locked Runtime component on the work image.
3. Confirm `runtime_ready` is added to `available_outputs` via inspection.

### Verification
Check that `runtime_ready` appears in `available_outputs` after installation. This confirms the prerequisite is met for dependent components.

### Constraints / Guardrails
- **Single-Use:** Installing `runtime_ready` when it is already present or with missing prerequisites voids the image.
- **No Overlap:** This skill is strictly for installing `runtime_ready` and does not include dependencies on other components (e.g., `glyph_ready` or `font_ready`).
- **Prerequisite Enforcement:** Must be installed before components like `font_ready`, `glyph_ready`, or `layout_ready` to avoid irreversible failures.

### Output
`runtime_ready` is produced, enabling downstream components that depend on it.
