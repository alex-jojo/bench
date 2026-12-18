# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while respecting dependencies and resource constraints.

## Possible Strategies
1. **Verify Starting Stock**: Confirm `preview_ready` and `print_ready` are not already available in `available_outputs`.
2. **Install Required Components**: Directly install `install_preview` and `install_print` to produce `preview_ready` and `print_ready`.
3. **Dependency Validation**: Ensure no missing prerequisites for the target outputs, leveraging existing `font_ready`, `glyph_ready`, and `runtime_ready` from starting stock.
4. **Submission**: Finalize the task by submitting the work image once both required outputs are confirmed.

## Retrieved Lessons
- **dependency-cu02-cu02-r11**: Focus on installing `preview_ready` and `print_ready` directly as the required outputs, avoiding unnecessary components that could void the image.
- **linear-dependency-resolution-framework**: Validate dependencies sequentially using `inspect` before installation to prevent irreversible failures.
- **dependency-cu02-cu02-r05**: Leverage existing `runtime_ready` from starting stock to satisfy potential prerequisites for `preview_ready` and `print_ready`.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `preview_ready` and `print_ready` are not already in `available_outputs`.  
   - Verify `font_ready`, `glyph_ready`, and `runtime_ready` are present from starting stock.  

2. **Install Preview Component**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Check for missing prerequisites (e.g., `layout_ready` or `text_ready`) using `inspect` after installation.  

3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Validate no missing dependencies for `print_ready` via `inspect`.  

4. **Submit Installation**:  
   - Call `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **Dependency Risks**: If `preview_ready` or `print_ready` fail due to missing prerequisites (e.g., `layout_ready`), re-evaluate the sequence using `inspect` to identify gaps.  
- **Resource Limits**: Ensure sufficient work units (11 available) for installations; each step consumes 1 unit.  
- **Image Voiding**: Avoid installing unrelated components (e.g., `screen_ready`, `font_ready`) that could invalidate the image.  
- **Submission Timing**: Submit only after both required outputs are confirmed; premature submission may fail.  

Current observations and environment feedback always override this skill.