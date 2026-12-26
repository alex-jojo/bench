---
name: dependency-cu02-cu02-r04
description: |
  Font Installation Dependency with Runtime Prerequisite Delegation
---

### Font Installation Dependency with Runtime Prerequisite Delegation

**Observed Conditions**  
- `font_ready` requires successful execution of `runtime-installation-prerequisite` (confirmed by trajectories where `font_ready` was installed after `runtime_ready` was established via the foundational runtime installation).  
- Direct installation of `font_ready` is valid when `runtime_ready` is already available (no intermediate steps required).  
- Installing unrelated components (e.g., `install_pdf`) after meeting the required output (`font_ready`) voids the image due to **missing_processing_prerequisite**, indicating dependencies for non-required components may exist but were not tested here.  

**Supported Rules**  
1. **Runtime Dependency**: `font_ready` requires `runtime_ready`, which is guaranteed by executing `runtime-installation-prerequisite` first.  
2. **Single-Use Installation**: Installing a component twice or installing with missing prerequisites (e.g., `pdf_ready` without untested dependencies) voids the image.  

**Unresolved Cases**  
- Whether `pdf_ready` (or other components) requires additional prerequisites beyond `runtime_ready` remains untested. The failure to install `pdf_ready` does not confirm its dependencies but rules out the possibility that `runtime_ready` alone suffices.  

**Alternative Explanations**  
- The `pdf_ready` failure might stem from a missing component unrelated to `font_ready` (e.g., `layout_ready` or `export_ready`). However, this is speculative and not confirmed by the trajectory.  

**Actionable Insight**  
Delegate runtime installation to `runtime-installation-prerequisite` before proceeding. Prioritize installing `font_ready` directly once runtime is confirmed. Avoid installing non-required components unless prerequisites are explicitly verified.

## Workflow
[reuse skill: runtime-installation-prerequisite | when: before installing font | provides: runtime_ready]
1. Confirm `runtime_ready` is available via inspection (ensured by the reused runtime-installation-prerequisite).
2. Execute `install_font` to produce `font_ready`.

## Verification
- `font_ready` must be available in the current image after successful execution of `runtime-installation-prerequisite` and `install_font`.

## Constraints / Guardrails
- This installation is single-use. Reinstalling `font_ready` after it is already ready will void the image.
- `runtime-installation-prerequisite` must be executed before installing `font_ready` to avoid irreversible failure.
