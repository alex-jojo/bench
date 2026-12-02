# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using an existing wall network, ensuring alignment with architectural plan geometry.

## Possible Strategies
1. Leverage pre-existing wall network (`wall_network`) from starting stock
2. Directly resolve door positions using network data
3. Publish final output without redundant preprocessing

## Retrieved Lessons
- **dependency-fp05-r01**: Wall network formation is prerequisite for door position resolution
- **dependency-fp05-r16**: Sequential processing ensures complete model assembly
- **dependency-fp05-r05**: Prior wall/opening processing is required for accurate door positioning

## Execution Checklist
- [ ] **Inspect inventory** to confirm `wall_network` is available
- [ ] **Execute** `resolve_door_positions` to calculate model coordinates
- [ ] **Publish** `door_positions` when all required outputs are confirmed

## Cautions
- Requires `wall_network` to be present in inventory
- Does not include wall extrusion or opening cuts (those steps are outside current scope)
- If `wall_network` is missing, this workflow will fail

Current observations and environment feedback always override this skill.