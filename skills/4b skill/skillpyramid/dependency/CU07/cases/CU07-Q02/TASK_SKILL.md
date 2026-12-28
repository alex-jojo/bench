# Install Export for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready` when no other components are already present.

## Possible Strategies
Install the Export component directly as it is the only required output not present in the starting stock. No additional components are needed since the starting stock already includes `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`.

## Retrieved Lessons
- **dependency-cu07-cu07-r02**: Use a sequential installation pattern for `export_ready`, but only if additional components are required. In this case, no further installations are needed.
- **dependency-cu07-cu07-r03**: Validate task-specific requirements for `font_ready`, but this is already satisfied in the starting stock.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `export_ready` is not present.  
2. **Install Export** using `install_export` to produce `export_ready`.  
3. **Submit** the work image via `submit_installation` once `export_ready` is confirmed.  

## Cautions
- Ensure no prerequisites are missing for `export_ready` (none are required in this scenario).  
- Check resource limits (work units) to avoid exceeding available resources.  
- Submit only when `export_ready` is explicitly confirmed.  

Current observations and environment feedback always override this skill.