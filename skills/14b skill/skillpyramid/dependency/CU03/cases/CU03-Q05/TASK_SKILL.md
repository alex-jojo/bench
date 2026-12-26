# Preview and Print Installation with Runtime Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with prerequisites for delivering Preview and Print outputs when Runtime, Font, and Glyph foundations are already satisfied.

## Possible Strategies
1. Leverage existing runtime_ready, font_ready, and glyph_ready as foundational prerequisites
2. Install Preview and Print components in sequence
3. Submit only when both target outputs are explicitly ready

## Retrieved Lessons
- From sequential-component-installation-with-runtime-prerequisites: Verify dependencies before installation, install in logical sequence, and submit only when all required outputs are ready
- From dependency-cu03-cu03-r14: Focus on required outputs, avoid extraneous installations, and validate prerequisites through inspection
- From dependency-cu03-cu03-r16: Confirm all prerequisites are met before installing components to avoid image voiding

## Execution Checklist
1. **Inspect** available_outputs to confirm runtime_ready, font_ready, and glyph_ready are already present
2. **Install Preview** component using install_preview (requires 1 work unit)
3. **Install Print** component using install_print (requires 1 work unit)
4. **Inspect** again to verify both preview_ready and print_ready are in available_outputs
5. **Submit** using submit_installation when both required outputs are confirmed

## Cautions
- Do not install components with unmet prerequisites (may void image)
- Verify existing stock before installing new components
- Submit only when both preview_ready AND print_ready are explicitly ready in available_outputs
- Avoid installing unrelated components like PDF or Export which may introduce untested dependencies
- With only 11 work units available, ensure no redundant installations are attempted

Current observations and environment feedback always override this skill.