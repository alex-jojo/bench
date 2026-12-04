# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstation delivery requiring export_ready and preview_ready outputs.

## Possible Strategies
Install required components in sequence after verifying their absence, then submit when both are ready. Leverage existing starting_stock components (font, glyph, runtime, text) without reinstalling them.

## Retrieved Lessons
- "dependency-cu11-cu11-r06" confirms glyph and font are already present per starting_stock
- "dependency-cu11-cu11-r08" highlights need to check required outputs against current state
- "component-installation-with-dependency-chain-validation" suggests validating component readiness before installation

## Execution Checklist
1. Verify export_ready and preview_ready are not already present in available_outputs (inspect if needed)
2. Install Export component using install_export (consumes 1 work unit)
3. Install Preview component using install_preview (consumes 1 work unit)
4. Confirm both export_ready and preview_ready appear in available_outputs
5. Submit installation using submit_installation

## Cautions
- Installing components that are already present will void the image
- Must ensure work_units are sufficient for installations (current count: 11)
- Submission must only occur when both required outputs are explicitly ready
- Avoid installing unrelated components that may have untested dependencies

Current observations and environment feedback always override this skill.