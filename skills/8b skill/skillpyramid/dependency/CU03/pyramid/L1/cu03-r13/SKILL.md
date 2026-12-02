---
name: dependency-cu03-cu03-r13
description: |
  Installs print_ready by reusing runtime/glyph foundation and sequential dependencies
---

### Skill: Print Installation Workflow  
**Supported Rules:**  
- Install components in the sequence: `Runtime → Glyph → Font → Raster → Print` to achieve `print_ready`.  
- Submit the installation only after all required outputs (including `print_ready`) are available.  
- Each installation consumes one work unit, and the order of independent installations may be reordered.  

**Observations:**  
- The trajectory successfully installs `print_ready` after sequentially installing prerequisite components (Runtime, Glyph, Font, Raster), suggesting a dependency chain.  
- No irreversible failures occurred, but the example does not confirm whether these components are strictly required or if alternative sequences could also work.  

**Unresolved Cases:**  
- **Untested Possibility:** `Print` might require additional components (e.g., `Layout`, `Text`) not explicitly installed in this case.  
- **Evidence Rules Out:** Installing `Print` without prior components (e.g., skipping `Runtime`) would likely fail, but this was not tested here.  

**Note:** This workflow is provisional and applies to the specific conditions of this instance. Alternative sequences or dependencies may exist but are not validated by the provided evidence.

## Purpose
Installs `print_ready` by first establishing the reusable runtime/glyph foundation, then sequentially installing font, raster, and print components.

## When to Use
Use when installing `print_ready` with the standard dependency chain of `Runtime → Glyph → Font → Raster → Print`.

## Inputs / Expected Context
- Starting stock must include `runtime_ready` (as per observed trajectories)
- No pre-installed `glyph_ready` (as per dependency rules)
- Available work units for installation

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready, glyph_ready]
2. [reuse skill: install_font | when: font_required | provides: font_ready]
3. [reuse skill: install_raster | when: raster_required | provides: raster_ready]
4. [reuse skill: install_print | when: print_required | provides: print_ready]

## Verification
Confirm `print_ready` is in available_outputs after installation. Verify intermediate outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready`) are available before proceeding to next steps.

## Constraints / Guardrails
- Must install `runtime_ready` and `glyph_ready` before proceeding to font/raster/print
- Installing any component with missing prerequisites voids the image
- Cannot be used for components that do not follow this specific dependency chain

## Output
Provides `print_ready` as the final output after successfully installing all prerequisite components
