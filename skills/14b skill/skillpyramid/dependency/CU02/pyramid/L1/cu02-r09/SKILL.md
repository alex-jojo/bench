---
name: dependency-cu02-cu02-r09
description: |
  PDF Installation Prerequisites with Runtime Reuse
---

### PDF Installation Prerequisites with Runtime Reuse

**Supported Rules:**  
- To achieve `pdf_ready`, installing `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` prior to `install_pdf` is a valid sequence. The foundational `runtime_ready` is now abstracted as a shared prerequisite through reuse reference, ensuring it is available before component installations.

**Applicability:**  
- This sequence works under the given constraints (no irreversibly failed operations, all installations completed without voiding the image). The reuse reference ensures `runtime_ready` is available as a mandatory first step, aligning with observed trajectories.

**Unresolved Cases:**  
- **Untested Possibility:** Alternative installation orders (e.g., skipping `glyph_ready` or reordering `font_ready`/`text_ready`) may also succeed, as the rules do not mandate strict dependencies.  
- **Evidence-Ruled-Out Case:** Installing `pdf_ready` without first installing `runtime_ready` is now explicitly prevented by the reuse reference, which enforces runtime installation as a prerequisite.

**Preserved Alternatives:**  
- The rules allow reordering of "independent legal installations," so other valid paths may exist. This example does not prove that the observed sequence is universally required.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before installing any component that depends on Runtime | provides: runtime_ready]
2. Execute `install_glyph` to produce `glyph_ready`.
3. Execute `install_font` to produce `font_ready`.
4. Execute `install_text` to produce `text_ready`.
5. Execute `install_layout` to produce `layout_ready`.
6. Execute `install_pdf` to produce `pdf_ready`.

## Verification
- `runtime_ready` must be available via the reuse reference before proceeding with any component installation.
- `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` must be available in the current image before executing `install_pdf`.

## Constraints / Guardrails
- The `runtime-installation-prerequisite` skill must be successfully executed before any dependent component installation.
- Reinstalling Runtime after it is already ready will void the image.
- Runtime must be installed via the reuse reference before any dependent component (Glyph, Font, Text, Layout, Preview, etc.) to avoid irreversible failure.

## Output
- `pdf_ready` (PDF component installation readiness, dependent on prerequisite components and runtime environment)
