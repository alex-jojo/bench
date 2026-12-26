# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components on the work image, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify runtime readiness from starting_stock
2. Install required dependencies (layout, text, screen) for Export and Preview
3. Install Export, Preview, and Print components
4. Submit the completed installation

## Retrieved Lessons
- **Runtime Prerequisite**: Confirm runtime_ready is already available from starting_stock (no need to reinstall)
- **Export Dependencies**: Requires layout_ready and text_ready (not in starting_stock)
- **Preview Dependencies**: Requires screen_ready (not in starting_stock)
- **Print Dependencies**: Requires runtime_ready (already available)

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm `runtime_ready` is in `available_outputs` (already present)
   - Check for missing components: layout_ready, text_ready, screen_ready

2. **Install Dependencies**:
   - `install_layout` → produces `layout_ready`
   - `install_text` → produces `text_ready`
   - `install_screen` → produces `screen_ready`

3. **Install Target Components**:
   - `install_export` → produces `export_ready`
   - `install_preview` → produces `preview_ready`
   - `install_print` → produces `print_ready`

4. **Final Verification**:
   - Use `inspect` to confirm all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`
   - Ensure no irreversible failures (e.g., `candidate_void`) occurred

5. **Submit Installation**:
   - Execute `submit_installation` when all required outputs are confirmed

## Cautions
- **Single-use Installation**: Installing components already in `available_outputs` voids the image
- **Prerequisite Order**: Missing dependencies (layout/text/screen) will cause installation failures
- **Work Units**: 11 units available for 6 installations + submission (sufficient)
- **Submission Condition**: Only submit when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed