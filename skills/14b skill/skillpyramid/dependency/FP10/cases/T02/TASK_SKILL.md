# Door Position Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate model-coordinate door positions from a pre-assembled floor plan with wall networks

## Possible Strategies
1. Use pre-existing wall_network and split_axes from starting_stock
2. Execute resolve_door_positions to calculate door positions
3. Validate output completeness before submission

## Retrieved Lessons
- wall-component-assembly-sequence: Demonstrates sequential processing of wall components and axes for spatial calculations
- dependency-fp10-r10: Shows proper workflow for model assembly with coordinate-based deliverables

## Execution Checklist
1. [Inspect] Confirm wall_network and split_axes are in starting_stock
2. [Process] Execute resolve_door_positions (if door_positions not already present)
3. [Validate] Ensure door_positions appears in available_outputs
4. [Submit] Use publish when door_positions is confirmed

## Cautions
- resolve_door_positions is single-use and irreversible
- Do not attempt door position resolution without a complete wall network
- Verify no other operations are modifying the model concurrently

Current observations and environment feedback always override this skill.