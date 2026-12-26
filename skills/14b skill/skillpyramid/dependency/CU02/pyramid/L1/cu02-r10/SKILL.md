---
name: dependency-cu02-cu02-r10
description: |
  Provisional Skill: Dependency Recognition for PDF Installation
---

### Provisional Skill: Dependency Recognition for PDF Installation

**Observed Conditions:**
- Installing `pdf_ready` failed with a "missing_processing_prerequisite" error after installing `glyph_ready` and `raster_ready`.
- The starting stock included `runtime_ready`, but this was insufficient for `pdf_ready`.
- The trajectory confirms that installing `pdf_ready` requires unmet prerequisites beyond `runtime_ready`.

**Supported Rules:**
- **Prerequisite Dependency:** `pdf_ready` depends on components not explicitly installed in the trajectory (e.g., `layout_ready`, `font_ready`, or others not tested).
- **Installation Order Matters:** Installing `pdf_ready` before resolving dependencies voids the image, even if `runtime_ready` is present.

**Untested Possibilities:**
- A specific sequence (e.g., `install_layout` → `install_font` → `install_pdf`) might satisfy prerequisites.
- `pdf_ready` could depend on multiple components (e.g., `layout_ready` + `font_ready`), not just one.

**Unresolved Cases:**
- The exact prerequisites for `pdf_ready` are unknown. The failure does not confirm whether a single missing component or multiple components caused the error.
- Alternative explanations (e.g., `pdf_ready` requiring `export_ready` or `print_ready`) remain plausible without further evidence.

**Preserved Inputs:**
- `runtime_ready` is valid and reusable.
- Independent operations like `inspect` and `submit_installation` are unaffected by the failure.

# Dependency Recognition for PDF Installation

## Purpose
Identify unmet prerequisites for `pdf_ready` installation, ensuring all dependencies (including those beyond `runtime_ready`) are resolved before attempting installation.

## When to Use
After confirming `runtime_ready` is available via [reuse skill: runtime-installation-prerequisite | when: before installing pdf_ready | provides: runtime_ready], when installing `pdf_ready` fails due to missing prerequisites.

## Inputs / Expected Context
- `runtime_ready` must be available (ensured via reuse reference).
- Trajectory includes prior attempts to install `glyph_ready` and `raster_ready`, which did not satisfy `pdf_ready` dependencies.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before installing pdf_ready | provides: runtime_ready]
2. Attempt to install `pdf_ready` using `install_pdf`.
3. If installation fails with "missing_processing_prerequisite", inspect available_outputs to identify unresolved dependencies (e.g., `layout_ready`, `font_ready`, etc.).
4. Install missing dependencies in a sequence that satisfies `pdf_ready` requirements.

## Verification
- `runtime_ready` must be available before attempting `pdf_ready` installation.
- `pdf_ready` installation must succeed only after all prerequisites are resolved.

## Constraints / Guardrails
- Reinstalling `runtime_ready` after it is already ready voids the image.
- `pdf_ready` installation must not be attempted without resolving all prerequisites.

## Output
- Identification of unmet prerequisites for `pdf_ready` installation.
- A sequence of required dependencies to resolve before `pdf_ready` can be installed.
