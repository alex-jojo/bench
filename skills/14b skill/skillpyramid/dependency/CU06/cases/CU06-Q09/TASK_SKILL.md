# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (preview_ready and print_ready) when export_ready is already present in the starting_stock, then submit when all required outputs are ready.

## Possible Strategies
Verify existing components, install missing ones in sequence, then submit when all required outputs are ready. Leverage validated dependency chains if needed, but no dependencies are required for preview or print in this specific task.

## Retrieved Lessons
- layout-installation-with-dependency-chain: Validated prerequisite sequences for component installation
- validate-and-install-dependency-chain: Ensured proper sequence management for dependent components

## Execution Checklist
1. Inspect available_outputs to confirm export_ready is already present (as per starting_stock)
2. Check if preview_ready is missing from available_outputs
3. Install preview_ready using install_preview (if missing)
4. Check if print_ready is missing from available_outputs
5. Install print_ready using install_print (if missing)
6. Submit installation via submit_installation when all required outputs (export_ready, preview_ready, print_ready) are present in available_outputs

## Cautions
- Avoid re-installing already-ready components to prevent image voiding
- Confirm component readiness before installation
- Do not install components with missing prerequisites (though none are required here)
- Submit only when all three required outputs are explicitly present in available_outputs

Current observations and environment feedback always override this skill.