# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) by validating and fulfilling its prerequisite dependencies, following resource constraints and avoiding irreversible failures.

## Possible Strategies
1. Use the `inspect` tool to validate current state and identify missing prerequisites for print_ready
2. Follow sequential dependency patterns observed in similar component chains (runtime → glyph → font → layout → print)
3. Install only required components in the correct order to avoid image voiding
4. Submit when print_ready is confirmed

## Retrieved Lessons
- From **component-installation-prerequisite-chain-pattern**: Always validate prerequisites via inspection before installing components, and follow sequential dependency chains to avoid failures.
- From **dependency-cu12-cu12-r05**: Confirmed that `Runtime` is a prerequisite for `Glyph`, which is already satisfied in the starting stock.
- From **dependency-cu12-cu12-r06**: Print installation may require additional unmet prerequisites beyond glyph and runtime, such as font and layout.

## Execution Checklist
1. **Inspect** available_outputs to confirm glyph_ready and runtime_ready are present (already in starting_stock)
2. **Check** if font_ready and layout_ready are present in available_outputs
3. If missing, **install_font** (requires runtime_ready) then **install_layout** (requires font_ready)
4. Once font_ready and layout_ready are available, **install_print** (requires glyph_ready and layout_ready)
5. **Submit_installation** when print_ready is confirmed in available_outputs

## Cautions
- Do not install print_ready without first validating all prerequisites via `inspect`
- Avoid assuming implicit dependencies not specified in tool descriptions
- Monitor work_units to prevent exhaustion (11 available, 13 remaining calls)
- If any prerequisite installation fails, the image is voided and the order ends

Current observations and environment feedback always override this skill.