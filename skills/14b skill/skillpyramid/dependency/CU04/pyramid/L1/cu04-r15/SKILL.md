---
name: dependency-cu04-cu04-r15
description: |
  Provisional Skill: Raster Installation Dependencies (delegating to shared process)
---

### Provisional Skill: Raster Installation Dependencies

**Observed Rule**:  
This skill delegates to the shared dependency-chain-installation-process to manage sequential installation of `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, and `raster` components with prerequisite validation.

**Applicability**:  
- **Required Output**: `raster_ready` requires sequential installation of dependencies via the shared process.  
- **Resource Constraints**: The shared process manages work unit consumption for each installation step.  

**Unresolved Cases**:  
- **Alternative Orders**: The shared process allows independent legal installations, but this case does not test them.  
- **Optional Components**: Unclear if all listed components are strictly required.  

**Evidence-Ruled-Out Possibilities**:  
- Direct installation of `raster` without prerequisite validation via the shared process would void the image.  

**Action Guidance**:  
[reuse skill: dependency-chain-installation-process | when: installing raster dependencies | provides: prerequisite validation and sequential installation]  
Delegate to the shared process with required outputs: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, and `raster_ready`. Submit only when all required outputs are confirmed.

## Purpose
Delegate raster component installation sequence management to the shared dependency-chain-installation-process with prerequisite validation.

## When to Use
- When installing raster dependencies requiring sequential validation of runtime, glyph, font, text, layout, and pdf components
- Before attempting raster installation with potential prerequisite conflicts

## Inputs / Expected Context
- Starting_stock with initial outputs (e.g., runtime_ready)
- Available_outputs list from the work image
- Required_output: `raster_ready`

## Workflow
1. Use `inspect` to verify available_outputs and remaining resources
2. [reuse skill: dependency-chain-installation-process | when: managing raster dependencies | provides: prerequisite validation and sequential installation]
3. Submit via `submit_installation` only when all required outputs are confirmed ready

## Verification
- Confirm `episode_completed_operations` includes all necessary installations in valid order through the shared process
- Ensure `submit_installation` is called only when all required outputs are explicitly available
- Validate no components were installed with unmet prerequisites

## Constraints / Guardrails
- Never install raster without prerequisite validation through the shared process
- Submit only when all required outputs are confirmed ready
- Avoid installing components that are already ready (wastes work units)
- Follow supplier rules: "installing with a missing prerequisite" permanently voids the image

## Output
- Valid work image with `raster_ready` and all dependencies confirmed
- No irreversible failures during installation sequence
- Explicit confirmation of prerequisite validation through the shared process
