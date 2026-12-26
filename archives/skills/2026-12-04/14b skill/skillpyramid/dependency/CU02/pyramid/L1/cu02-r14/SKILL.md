---
name: dependency-cu02-cu02-r14
description: |
  Provisional Skill: Dependency Resolution for Print Installation with Prerequisite Delegation
---

### Provisional Skill: Dependency Resolution for Print Installation with Prerequisite Delegation

**Supported Rules:**
- **Prerequisite Check:** Installing components like `preview_ready` requires untested prerequisites (e.g., `layout_ready` or `export_ready`). The trajectory confirms that attempting `install_preview` failed due to a missing prerequisite, ruling out its viability without further investigation.
- **Direct Target Installation:** The required output `print_ready` was never installed. While the trajectory attempted unrelated components (e.g., `glyph`, `raster`), no steps addressed `print_ready` directly. This suggests that `print_ready` might have independent prerequisites or be installable without prior steps, but this remains untested.

**Applicability:**
- The evidence rules out installing `preview_ready` without resolving its prerequisites. It does not confirm whether `print_ready` can be installed directly or requires dependencies like `preview_ready` or others.

**Unresolved Cases:**
- Whether `print_ready` can be installed independently of other components (e.g., `preview_ready`).
- What specific prerequisites are required for `preview_ready` (e.g., `layout_ready`, `export_ready`, etc.).

**Alternative Explanations:**
- The failure to submit `print_ready` might stem from either (1) unattempted direct installation of `print_ready` or (2) unmet dependencies for `print_ready` that were not explored. The trajectory’s focus on unrelated components does not clarify this.

## Purpose
Resolve dependencies for print-related installations by delegating foundational prerequisites to a shared atomic sequence.

## When to Use
When installing `print_ready` or resolving prerequisites for `preview_ready`, ensuring the core dependency chain is already satisfied via reuse.

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: installing print-related components | provides: runtime → glyph → font → text → layout dependency chain]
2. Attempt to install `install_print` → produces `print_ready` (if prerequisites are satisfied)

## Verification
Confirm `print_ready` is present in `available_outputs` after executing the core prerequisite sequence and attempting `install_print`.

## Constraints / Guardrails
- The core prerequisite sequence must be completed before attempting `install_print`
- Reinstalling already-ready components (e.g., `runtime_ready` after first install) will void the image
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied

## Output
`print_ready` installed if prerequisites are satisfied, or unresolved dependency cases identified for further investigation.
