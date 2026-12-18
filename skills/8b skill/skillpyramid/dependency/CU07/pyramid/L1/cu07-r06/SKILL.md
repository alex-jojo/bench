---
name: dependency-cu07-cu07-r06
description: |
  Installs components with sequential prerequisite validation using a shared atomic skill
---

### Provisional Skill: Dependency-Ordered Component Installation  
**Supported Rules**:  
1. **Prerequisite Validation**: Install components only after verifying all required prerequisites are met. Installing a component with missing dependencies voids the image and ends the order.  
2. **Independent Installations**: Components like `font_ready`, `text_ready`, and `layout_ready` can be installed in parallel if their dependencies are satisfied, but critical paths (e.g., `preview_ready`) require explicit prerequisite checks.  
3. **Resource Management**: Each installation consumes 1 work unit. Monitor remaining work units to avoid premature exhaustion.  

**Observations**:  
- The trajectory successfully installed `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` without voiding the image.  
- The failed `install_preview` step (step 5) was caused by a **missing processing prerequisite**, as the system explicitly ruled out invalid actions due to unmet dependencies.  
- The starting stock included `runtime_ready`, which was not a prerequisite for `preview`, indicating the failure stemmed from an unlisted dependency or an untested interaction.  

**Unresolved Cases**:  
- The exact prerequisite for `preview_ready` is unspecified in the evidence. While the system rules out invalid actions (e.g., installing `preview` without `layout_ready`), alternative explanations (e.g., `export_ready` or `print_ready` as hidden dependencies) remain possible.  
- The failure does not establish a universal "never" rule for `preview`, as the trajectory only demonstrates one instance.  

**Applicability**: This skill applies to work orders requiring multiple component installations where dependencies are non-trivial. It emphasizes validating prerequisites before critical steps (e.g., `preview`) to avoid irreversible failures.

## Workflow
[reuse skill: sequential-prerequisite-installation | when: dependency sequence validation | provides: glyph → font → text → layout → raster → pdf → export installation]

## Verification
- Confirm that the sequence of installations is delegated to the shared skill.  
- Ensure `export_ready` is the final output after the shared skill completes.  

## Constraints / Guardrails
- The shared skill must be called exactly once for the full sequence.  
- Skipping or modifying the sequence voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

## Output
- The shared skill's output `export_ready` is the final result of the dependency-ordered installation process.
