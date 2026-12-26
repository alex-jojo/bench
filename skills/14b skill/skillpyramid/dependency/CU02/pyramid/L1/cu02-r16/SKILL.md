---
name: dependency-cu02-cu02-r16
description: |
  Provisional Skill: Raster Dependency Rule with Runtime Prerequisite
---

### Provisional Skill: Raster Dependency Rule with Runtime Prerequisite

**Supported Rules:**
- **Raster prerequisite:** Installing components like `Print` requires `raster_ready` to be already present. The trajectory shows that attempting `install_print` failed due to a "missing_processing_prerequisite," which was likely `raster_ready`.

**Applicability:**
- The task required delivering `raster_ready`, but the user installed unrelated components (`glyph`, `font`, `text`, etc.) first. This sequence did not satisfy the implicit dependency of `raster_ready` for later steps. The failure at `install_print` confirms that `raster_ready` must be installed *before* components that depend on it.

**Unresolved Cases:**
- **Untested possibility:** Directly installing `raster_ready` (via `install_raster`) might have fulfilled the task without voiding the image. The trajectory does not test this path.
- **Alternative explanation:** The user may have misunderstood dependencies, assuming other components (e.g., `layout`, `screen`) were prerequisites for `raster_ready`, but the evidence rules out this assumption.

**Observations:**
- The `install_print` failure explicitly links to a missing prerequisite, which is logically `raster_ready` (since `print_ready` depends on raster processing).
- Installing components unrelated to `raster_ready` does not contribute to the required output and risks voiding the image if dependencies are unmet.

# Provisional Skill: Raster Dependency Rule with Runtime Prerequisite

## Purpose
Ensure `raster_ready` is available for components like `Print` by addressing dependencies, with a prerequisite check for the foundational Runtime environment.

## When to Use
When installing components that depend on `raster_ready` (e.g., `Print`) or troubleshooting failures related to missing raster processing capabilities.

## Inputs / Expected Context
- No specific inputs required. However, the foundational `runtime_ready` must be installed first via the [reuse skill: runtime-installation-prerequisite | when: before installing raster_ready | provides: runtime_ready].

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before installing raster_ready | provides: runtime_ready]
2. Execute `install_raster` to produce `raster_ready` if not already present.
3. Confirm `raster_ready` is available via inspection.

## Verification
- `runtime_ready` must be available in the current image (via the shared prerequisite).
- `raster_ready` must be available in the current image before proceeding with any component installation that depends on it.

## Constraints / Guardrails
- This installation is single-use. Reinstalling Raster after it is already ready will void the image.
- Runtime must be installed before any dependent component (including Raster) to avoid irreversible failure.
- Installing unrelated components (e.g., `glyph`, `font`, `text`) without first ensuring `raster_ready` risks voiding the image.

## Output
- `raster_ready` (the raster processing capability required for components like `Print`)
