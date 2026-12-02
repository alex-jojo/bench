# Install Export and Print for Workstation Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in a minimal sequence to achieve the required outputs, ensuring no unnecessary installations and adherence to single-release constraints.

## Possible Strategies
1. **Inspect the current state** to confirm no pre-installed components (starting stock has none).  
2. **Install Export** using `install_export` to produce `export_ready`.  
3. **Install Print** using `install_print` to produce `print_ready`.  
4. **Submit** once both outputs are confirmed in `available_outputs`.  

## Retrieved Lessons
- **component-installation-dependency-chain**: Install components in a minimal sequence to avoid voiding the image.  
- **dependency-chain-execution-framework**: Prioritize required outputs over optional installations.  
- **dependency-cu12-cu12-r08**: Avoid installing components with unmet prerequisites (no pre-installed components here).  

## Execution Checklist
1. **Inspect** the workstation to verify `available_outputs` is empty and no prerequisites are missing.  
2. **Install Export** using `install_export` (consumes 1 work unit, produces `export_ready`).  
3. **Verify** `export_ready` is added to `available_outputs`.  
4. **Install Print** using `install_print` (consumes 1 work unit, produces `print_ready`).  
5. **Verify** `print_ready` is added to `available_outputs`.  
6. **Submit** using `submit_installation` when both outputs are ready.  

## Cautions
- **No pre-installed components**: Starting stock has none, so no prior installations to skip.  
- **Work unit limit**: Ensure 2 work units are available (11 remaining initially).  
- **No redundant installations**: Avoid installing unrelated components (e.g., `install_runtime` or `install_font`).  
- **Failure handling**: If an installation fails (e.g., missing prerequisites), the image is voided and the order ends.  

Current observations and environment feedback always override this skill.