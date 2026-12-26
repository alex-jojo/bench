---
name: dependency-cu03-cu03-r16
description: |
  Provisional Skill: Component Installation Dependency Awareness
---

### Provisional Skill: Component Installation Dependency Awareness

**Supported Rules:**
- **Prerequisite Validation:** Before installing a component, confirm that all required prerequisites (explicit or inferred) are already present in `available_outputs`. Installing a component with unmet prerequisites voids the image.
- **Target-Focused Installation:** Only install components directly required for the `required_output`. Installing non-essential components (e.g., `preview_ready` when `raster_ready` is the goal) risks unnecessary failures.

**Applicability:**
- Observed in trajectory `CU03-R16`: Installing `preview_ready` failed due to a "missing_processing_prerequisite" after `raster_ready` was achieved. This confirms that even if a component is installed after the target output is met, unmet prerequisites for that component will void the image.
- The starting stock included `runtime_ready`, but no other components. The successful steps (e.g., `install_glyph`, `install_layout`, `install_raster`) suggest that some components may have implicit dependencies on earlier installations.

**Unresolved Cases:**
- The exact prerequisites for `preview_ready` are unspecified in the tool descriptions. Alternative explanations include dependencies on uninstalled components (e.g., `print_ready`, `export_ready`) or an order dependency not enforced by the system.
- The evidence rules out installing `preview_ready` without its prerequisites but does not confirm whether reordering steps (e.g., installing `print_ready` first) could have resolved the failure.

**Preserved Alternatives:**
- If `preview_ready` required `print_ready`, installing `print_ready` before `preview_ready` might have succeeded. However, this remains untested in the provided trajectory.
