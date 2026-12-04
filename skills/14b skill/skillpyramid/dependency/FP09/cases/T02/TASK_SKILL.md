# Resolve Door Positions in Structural Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using an already-prepared structural base (assembled_plan, split_axes, wall_network).

## Possible Strategies
Leverage existing structural plan elements to directly resolve door positions without recalibrating fragments or reprocessing axes.

## Retrieved Lessons
- process-structural-axes: Structural calibration and axis processing are foundational for coordinate resolution
- dependency-fp09-r01: Door position resolution depends on a structured wall network
- dependency-fp09-r17: Wall network assembly is prerequisite for model coordinate calculations

## Execution Checklist
1. Confirm assembled_plan, split_axes, and wall_network are present in starting_stock
2. Execute resolve_door_positions tool to produce door_positions
3. Verify door_positions is in confirmed inventory
4. Use publish tool to submit deliverable

## Cautions
- Ensure wall_network is fully formed before resolving positions
- Verify split_axes integrity for accurate coordinate mapping
- Avoid redundant processing of already-calibrated fragments

Current observations and environment feedback always override this skill.