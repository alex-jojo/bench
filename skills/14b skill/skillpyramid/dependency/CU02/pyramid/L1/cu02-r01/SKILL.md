---
name: dependency-cu02-cu02-r01
description: |
  Provisional Skill: Export Component Installation Sequence with Runtime Prerequisite Delegation
---

### Provisional Skill: Export Component Installation Sequence with Runtime Prerequisite Delegation

**Observed Rule:**  
This sequence requires installing the `Export` component after ensuring `Runtime` is installed (via reuse reference) and other dependencies (`Glyph`, `Font`, `Text`, `Layout`, `PDF`). The successful submission of `export_ready` depends on completing these intermediate installations in sequence, as evidenced by incremental output availability.

**Applicability:**  
While the public instructions allow reordering of independent installations, this sequence reflects observed dependencies. The `Runtime` prerequisite is now abstracted as a reusable atomic step.

**Unresolved Cases:**  
- **Untested Possibility:** Could `Export` be installed directly if only `Runtime` is present, bypassing other components? The evidence does not rule this out.  
- **Evidence-Ruled-Out Possibility:** Installing `Export` without first installing `Runtime` (or other intermediate components) would fail here, as `Runtime` is now guaranteed via reuse reference.  

**Alternative Explanations Preserved:**  
The observed sequence may reflect a specific supplier-locked dependency chain, but the public task allows for independent installations. Future tasks should test whether subsets of these components (e.g., omitting `Glyph` or `PDF`) could still enable `export_ready` under different starting conditions.  

**Key Constraint:**  
Installation attempts must avoid redundant steps (e.g., reinstalling already-ready components) to prevent voiding the image. Inspect tool use is recommended to validate prerequisites before installation.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before component installation | provides: runtime_ready]
2. Execute `install_glyph` to produce `glyph_ready`.
3. Execute `install_font` to produce `font_ready`.
4. Execute `install_text` to produce `text_ready`.
5. Execute `install_layout` to produce `layout_ready`.
6. Execute `install_pdf` to produce `pdf_ready`.
7. Execute `install_export` to produce `export_ready`.

## Verification
- `runtime_ready` must be available (via reuse reference) before proceeding.
- `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` must be available before installing `Export`.
- `export_ready` must be available in the current image for submission.

## Constraints / Guardrails
- Reuse reference to `runtime-installation-prerequisite` is single-use. Reattempting it will void the image.
- Avoid reinstalling `Runtime` after it is already ready via reuse reference.
- Install dependent components in sequence to prevent irreversible failure.
