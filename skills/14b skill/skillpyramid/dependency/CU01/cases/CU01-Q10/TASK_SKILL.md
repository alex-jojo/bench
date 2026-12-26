# Preview Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations where Preview is the only missing output requirement.

## Possible Strategies
1. Verify Preview is not already present in starting_stock
2. Install Preview using install_preview tool
3. Confirm all required outputs are ready
4. Submit via submit_installation when complete

## Retrieved Lessons
- component-installation-with-dependency-chain: Highlights need to check for hidden dependencies
- dependency-cu01-cu01-r01: Shows pattern of installing single missing component when others are present
- dependency-cu01-cu01-r08: Suggests verifying component readiness before installation

## Execution Checklist
1. [Inspect] Confirm preview_ready is not already in available_outputs
2. [Install] Execute install_preview if not already present
3. [Verify] Ensure all required outputs (including preview_ready) are ready
4. [Submit] Use submit_installation when all required outputs are confirmed

## Cautions
Must ensure no hidden prerequisites for Preview installation exist beyond what's explicitly documented in the tools list. Installing Preview when other components are already present requires careful verification of dependencies. If Preview has unlisted dependencies, installation may void the image.

Current observations and environment feedback always override this skill.