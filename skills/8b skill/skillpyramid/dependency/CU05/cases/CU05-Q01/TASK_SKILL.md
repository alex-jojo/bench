# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on the workstation, ensuring all prerequisite components are installed first and both target outputs are available before submission.

## Possible Strategies
1. Verify runtime_ready is available from starting_stock
2. Install layout_ready (prerequisite for export)
3. Install export_ready
4. Install preview_ready (with confirmed prerequisites)
5. Submit when both outputs are ready

## Retrieved Lessons
- **Runtime Prerequisite**: runtime_ready is foundational for multiple components (dependency-cu05-cu05-r02, dependency-cu05-cu05-r12, runtime-installation)
- **Export Dependency**: export_ready requires runtime_ready and layout_ready (dependency-cu05-cu05-r02)
- **Preview Dependency**: preview_ready requires runtime_ready and potentially other components (dependency-cu05-cu05-r12)
- **Installation Order**: Components must be installed in dependency-respecting order to avoid voiding the image

## Execution Checklist
1. **Initial Inspection**: 
   - Use `inspect` to confirm available_outputs contains runtime_ready (from starting_stock)
   - Verify remaining_work_units (11) and remaining_calls (13)

2. **Install Layout**:
   - Execute `install_layout` to produce layout_ready
   - This satisfies export_ready's prerequisite (dependency-cu05-cu05-r02)

3. **Install Export**:
   - Execute `install_export` to produce export_ready
   - Confirm layout_ready is in available_outputs before installation

4. **Install Preview**:
   - Execute `install_preview` to produce preview_ready
   - Ensure runtime_ready (already present) and any other required components are available

5. **Final Verification**:
   - Use `inspect` to confirm both export_ready and preview_ready are in available_outputs
   - Ensure no prerequisites are missing for preview installation

6. **Submission**:
   - Execute `submit_installation` when both required outputs are confirmed

## Cautions
- **Single-use Installation**: Installing components when already present voids the image
- **Prerequisite Validation**: Always verify available_outputs before installation
- **Resource Management**: Each installation consumes 1 work unit (total 3 units for layout/export/preview)
- **Dependency Risks**: Preview may require additional components not explicitly listed in starting_stock
- **Order Sensitivity**: Legal installations can be reordered but dependencies must be resolved before final steps

Current observations and environment feedback always override this skill.