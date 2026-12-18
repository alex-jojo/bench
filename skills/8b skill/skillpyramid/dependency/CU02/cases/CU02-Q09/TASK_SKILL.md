# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the target workstation requirements, ensuring all required outputs are ready before submission.

## Possible Strategies
1. **Inspect Initial State**: Verify available outputs and resources to identify missing components.
2. **Install Preview**: Use `install_preview` to achieve `preview_ready` if prerequisites are met.
3. **Install Print**: Use `install_print` to achieve `print_ready` if prerequisites are met.
4. **Submit**: Finalize the installation once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed.

## Retrieved Lessons
- **Prioritize Required Outputs**: Focus on `preview_ready` and `print_ready` as they are not pre-installed. Avoid installing unrelated components (e.g., `raster_ready`) unless dependencies explicitly require them.
- **Dependency Validation**: Ensure prerequisites for `preview_ready` and `print_ready` are met before installation. For example, `preview_ready` may depend on `layout_ready` or `text_ready`, which are already present in starting_stock.
- **Resource Management**: Use remaining work units efficiently (11 units available). Each installation consumes 1 unit, so prioritize critical components to avoid premature termination.

## Execution Checklist
- **Step 1: Inspect**  
  Use `inspect` to confirm `export_ready` is already present and verify missing components.  
  *Action*: `inspect`  

- **Step 2: Install Preview**  
  Install `preview_ready` if not already present. Ensure no missing prerequisites (e.g., `layout_ready` or `text_ready`).  
  *Action*: `install_preview`  

- **Step 3: Install Print**  
  Install `print_ready` if not already present. Validate dependencies (e.g., `raster_ready` if required).  
  *Action*: `install_print`  

- **Step 4: Submit**  
  Confirm `export_ready`, `preview_ready`, and `print_ready` are in `available_outputs` before submitting.  
  *Action*: `submit_installation`  

## Cautions
- **Avoid Unnecessary Installations**: Do not install components not required for the target outputs (e.g., `raster_ready`) to prevent resource waste or image voiding.  
- **Dependency Risks**: If `install_preview` or `install_print` fails due to missing prerequisites, re-evaluate the sequence. For example, `print_ready` may require `raster_ready`, which is not in starting_stock.  
- **Work Unit Limits**: With 11 units available, ensure installations are prioritized to avoid exceeding limits.  
- **Single-Use Installations**: Installing a component already present or with missing prerequisites voids the image. Always verify state before proceeding.  

Current observations and environment feedback always override this skill.