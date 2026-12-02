# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs, leveraging existing Export readiness and resource constraints.

## Possible Strategies
1. Confirm Export is already ready (as per starting stock).  
2. Install Preview if not present.  
3. Install Print if not present.  
4. Submit installation once all required outputs are ready.  

## Retrieved Lessons
- **sequential-component-installation-framework**: Ensure components are installed in valid sequences to avoid irreversible failures.  
- **dependency-cu08-cu08-r01**: Validate component installations against starting stock and required outputs.  
- **dependency-cu08-cu08-r16**: Verify outputs are explicitly tied to required targets, not unrelated components.  

## Execution Checklist
1. **Inspect** the current image to confirm `export_ready` is already present.  
2. **Install Preview** if `preview_ready` is not in `available_outputs`.  
3. **Install Print** if `print_ready` is not in `available_outputs`.  
4. **Submit** the work order only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.  

## Cautions
- **Do not install already-ready components** (e.g., `export_ready` is pre-installed).  
- **Check work units** before installation; each install consumes one unit.  
- **Verify submission conditions** (all required outputs present) before finalizing.  
- **Avoid invalid sequences** (e.g., installing Print before Preview if dependencies exist).  

Current observations and environment feedback always override this skill.