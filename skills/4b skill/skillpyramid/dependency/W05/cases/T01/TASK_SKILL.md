# Run Assembly Station

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output (`output:assemble_unit`) directly via the `assemble_unit` tool when no prior processing operations are indicated in the starting stock.

## Possible Strategies
Execute the `assemble_unit` tool directly since the starting stock confirms no prior processing has been performed. No additional core/joint processing is required in this scenario.

## Retrieved Lessons
- **hierarchical-sequential-core-joint-assembly**: Core/joint processing is typically required for assembly, but this case explicitly states no prior operations are needed.
- **dependency-w05-r01**: When no prior processing exists, direct tool execution (e.g., `treat_core`) is sufficient. This logic applies here for `assemble_unit`.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing operations are listed (`"No listed processing operation has been performed on the supplied stock"`).
2. **Run Assembly Station**: Execute `assemble_unit` to produce `output:assemble_unit`.
3. **Verify Output**: Use `inspect` to confirm `output:assemble_unit` is present in `available_outputs`.
4. **Submit**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Ensure no prerequisite operations are missing before executing. The starting stock explicitly states no prior processing has occurred.
- If `inspect` reveals missing outputs, re-evaluate whether core/joint processing is required (though this case does not necessitate it).
- Resource constraints (work units) must be sufficient for the `assemble_unit` operation.