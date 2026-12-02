# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the required outputs, ensuring all prerequisites are met to avoid voiding the image.

## Possible Strategies
1. **Check available outputs** to identify missing components (export_ready, preview_ready, print_ready).
2. **Install prerequisites** for Preview (text_ready, layout_ready, pdf_ready) using a standardized sequence.
3. **Install Preview** after prerequisites are confirmed.
4. **Install Export and Print** directly if not already ready.
5. **Submit** when all required outputs are confirmed.

## Retrieved Lessons
- **Use shared installation sequences** (e.g., `installation-sequence-core`) for foundational components to ensure dependency chains are met.
- **Delegate non-prerequisite installations** to core patterns to avoid redundant steps.
- **Avoid installing components with missing prerequisites** to prevent voiding the image.

## Execution Checklist
1. **Inspect** the current image to verify available outputs (`inspect`) and remaining resources.
2. **Check if export_ready is missing**: If not present, install `install_export`.
3. **Check if preview_ready is missing**: 
   - Install `install_text`, `install_layout`, and `install_pdf` in sequence using `installation-sequence-core` if not already ready.
   - Install `install_preview` after confirming all prerequisites.
4. **Check if print_ready is missing**: If not present, install `install_print`.
5. **Submit** the installation when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Cautions
- **Ensure all prerequisites** are installed before installing Preview to avoid voiding the image.
- **Do not reinstall components** that are already ready, as this voids the image.
- **Verify** that `installation-sequence-core` completes successfully before attempting `install_preview`.
- **Submit only when all required outputs** are confirmed in `available_outputs`.
- **Use `inspect`** to confirm state changes and avoid invalid actions.