# Export and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the target outputs of `export_ready` and `print_ready` when no pre-installed components exist.

## Possible Strategies
1. **Direct Installation**: Since no components are pre-installed, install `export_ready` and `print_ready` directly without intermediate steps.
2. **Parallel Execution**: Leverage independent installation rules to install both components simultaneously when no dependencies exist.
3. **Validation First**: Use `inspect` to confirm no pre-installed components before proceeding.

## Retrieved Lessons
- **Prioritize Required Outputs**: Focus on installing `export_ready` and `print_ready` directly, as they are the explicitly required outputs (from `dependency-cu02-cu02-r16`).
- **Avoid Redundant Steps**: Skip non-essential components like `font_ready` or `layout_ready` to conserve work units (from `dependency-cu02-cu02-r14`).
- **Sequential Dependency Checks**: Ensure no missing prerequisites by inspecting the state before installation (from `linear-dependency-resolution-framework`).

## Execution Checklist
- **Step 1: Inspect Initial State**  
  Use `inspect` to confirm no pre-installed components.  
  *Action*: `inspect`  
  *Check*: `available_outputs` must be empty.

- **Step 2: Install Export Component**  
  Install `export_ready` using `install_export`.  
  *Action*: `install_export`  
  *Check*: `export_ready` must not already exist in `available_outputs`.

- **Step 3: Install Print Component**  
  Install `print_ready` using `install_print`.  
  *Action*: `install_print`  
  *Check*: `print_ready` must not already exist in `available_outputs`.

- **Step 4: Submit Installation**  
  Submit the image only when both `export_ready` and `print_ready` are in `available_outputs`.  
  *Action*: `submit_installation`  
  *Check*: `available_outputs` includes both `export_ready` and `print_ready`.

## Cautions
- **No Pre-Installed Components**: Starting stock explicitly states no ready outputs, so all installations are required.
- **Work Unit Limit**: 11 work units are available; each installation consumes 1 unit. Installing both components uses 2 units, leaving 9 for potential errors or retries.
- **No Dependencies**: Since no prerequisites are mentioned, installing `export_ready` and `print_ready` directly avoids unnecessary steps.
- **Single-Use Rule**: Reinstalling or skipping steps will void the image, so ensure all required components are installed in one pass.

Current observations and environment feedback always override this skill.