

## Dependencies
| Component         | Prerequisites                                  |
|------------------|-----------------------------------------------|
| install_runtime   | None → produces runtime_ready                 |
| install_glyph     | runtime_ready → produces glyph_ready          |
| install_font      | glyph_ready, runtime_ready → produces font_ready |
| install_text      | font_ready, glyph_ready → produces text_ready  |
| install_layout    | text_ready, font_ready, glyph_ready → produces layout_ready |
| install_raster    | layout_ready, text_ready, font_ready, glyph_ready, runtime_ready → produces raster_ready |
| install_screen    | layout_ready, text_ready, font_ready, glyph_ready, runtime_ready → produces screen_ready |
| install_preview   | screen_ready, layout_ready, text_ready, font_ready, glyph_ready, runtime_ready → produces preview_ready |
| install_print     | raster_ready, layout_ready, text_ready, font_ready, glyph_ready, runtime_ready → produces print_ready |
| submit_installation | required_output → produces task_success     |

## Component Installation Rules

### 1. Required Output Constraint
- **Condition**: The task's `required_output` must be the only component installed.
- **Effect**: Installing any component other than the required_output (e.g., `pdf`, `export`, `preview`) permanently voids the image and ends the order.

### 2. Prerequisite Dependency
- **Condition**: Before installing the required_output, all its prerequisites (e.g., `raster_ready` for `pdf_ready`) must be present in `available_outputs`.
- **Effect**: Installing a component without its prerequisites (e.g., installing `pdf` without `raster_ready`) causes an irreversible failure.

### 3. Resource Usage
- **Condition**: Each installation consumes 1 work unit. If `work_units` < 1, installation has no effect.
- **Effect**: Attempting to install components after exhausting `work_units` results in failed actions.

## Ordered Decisions
1. install_runtime must precede all other installations
2. required_output must be the final installed component before submission
3. submit_installation is executed only after required_output is available

## State Transitions
- install_*: work_units -= 1, available_outputs += produced_output
- submit_installation: requires required_output in available_outputs, ends order

## Selection Constraints
- Only install components not already in available_outputs
- Submit only when required_output is in available_outputs and work_units >= 0
