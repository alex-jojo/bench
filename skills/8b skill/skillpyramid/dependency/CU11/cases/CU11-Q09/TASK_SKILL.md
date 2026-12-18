# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation requirements, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify starting stock components and identify missing prerequisites
2. Install required components in dependency-respecting order
3. Confirm all required outputs are ready before submission

## Retrieved Lessons
- Use the runtime → glyph → font sequence as foundational prerequisites (from install-runtime-glyph-font-sequence)
- Follow the preview dependency chain requiring text and layout (from dependency-cu11-cu11-r12)
- Manage work units carefully during sequential installations (from dependency-cu11-cu11-r17)

## Execution Checklist
1. **Verify Starting Stock**: 
   - Confirm `export_ready` is already present from starting stock
   - Check for presence of `text_ready` (missing in starting stock)
   - Verify `layout_ready` is available from starting stock

2. **Install Text Component**:
   - Execute `install_text` to produce `text_ready`
   - Confirm `text_ready` appears in available_outputs

3. **Install Preview Component**:
   - Execute `install_preview` to produce `preview_ready`
   - Validate `preview_ready` is added to available_outputs

4. **Install Print Component**:
   - Execute `install_print` to produce `print_ready`
   - Ensure `print_ready` appears in available_outputs

5. **Submit Installation**:
   - Execute `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed ready
   - Verify submission success before ending the work order

## Cautions
- Do not install components with missing prerequisites (e.g., install `preview_ready` only after `text_ready` is present)
- Monitor work_units (initially 11, consumes 1 per installation)
- Ensure all required outputs are present before submission
- Avoid installing components already in starting_stock to prevent image voiding
- Track remaining_calls (initially 13, consumes 1 per action)