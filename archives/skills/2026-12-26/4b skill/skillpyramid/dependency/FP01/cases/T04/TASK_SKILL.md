# Cut Openings for Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in wall solids to generate the required output `walls_with_openings` using the available wall network data.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from the existing `wall_network` using `extrude_walls`.
2. **Cut Openings**: Apply `cut_openings` to the resulting `wall_solids` to create `walls_with_openings`.
3. **Publish**: Confirm `walls_with_openings` is in the inventory before using `publish`.

## Retrieved Lessons
- **dependency-fp01-r05 (Sequential Wall Processing for Openings)**: Requires extruding walls before cutting openings.
- **dependency-fp01-r11 (Provisional Skill for Wall Processing)**: Confirms `cut_openings` is the final step for the required output.

## Execution Checklist
1. **Check for `wall_solids`**: If not present, run `extrude_walls` on `wall_network` to generate it.
2. **Run `cut_openings`**: Apply this tool to `wall_solids` to produce `walls_with_openings`.
3. **Verify Inventory**: Ensure `walls_with_openings` is confirmed in the inventory before proceeding.
4. **Publish**: Use `publish` only when all required artifacts are confirmed.

## Cautions
- Ensure `wall_solids` are available before cutting. If missing, prioritize `extrude_walls` first.
- Monitor work units and remaining calls to avoid exceeding limits.
- Do not reuse completed tools or inputs that are not in the confirmed inventory.
- If `cut_openings` fails, recheck `wall_solids` availability and resource constraints.

Current observations and environment feedback always override this skill.