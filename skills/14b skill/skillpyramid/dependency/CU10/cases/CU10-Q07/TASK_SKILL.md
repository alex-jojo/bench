# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no preloaded outputs, ensuring dependencies are met and the image remains valid

## Possible Strategies
Verify prerequisites for both components using the shared verification sequence, install required dependencies first, then install target components in optimal order, and submit when both outputs are ready

## Retrieved Lessons
- **prerequisite-verification-sequence**: Ensures no redundant installations and confirms prerequisites before component installation
- **dependency-cu10-cu10-r14**: Highlights that Print requires raster and runtime components as prerequisites
- **dependency-cu10-cu10-r01**: Demonstrates how to validate Export installation prerequisites through shared verification

## Execution Checklist
1. Use inspect tool to read available_outputs and remaining resources
2. Use prerequisite-verification-sequence to confirm Export and Print installation readiness
3. If raster_ready or runtime_ready are missing (common Print dependencies), install them first
4. Install Export component using install_export
5. Install Print component using install_print
6. Verify both export_ready and print_ready are in available_outputs
7. Submit installation using submit_installation when both outputs are confirmed

## Cautions
- Never install Print without confirming raster_ready and runtime_ready are available
- Always verify prerequisites before installing any component to avoid image voiding
- Submit only when both required outputs are explicitly confirmed in available_outputs
- Ensure work units are available before attempting any installation

Current observations and environment feedback always override this skill.