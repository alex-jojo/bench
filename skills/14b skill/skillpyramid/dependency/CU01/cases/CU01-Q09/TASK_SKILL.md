# Export, Preview, and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring export_ready, preview_ready, and print_ready outputs when Export is already partially pre-installed

## Possible Strategies
1. Verify Export is already ready from starting_stock
2. Install only the missing Preview and Print components
3. Confirm all required outputs are ready before submission

## Retrieved Lessons
- Component installation sequences require verifying dependencies before installation (component-installation-with-dependency-chain)
- Print component installation appears to have no external prerequisites (dependency-cu01-cu01-r14)
- Font installation dependencies were already resolved in the starting_stock (dependency-cu01-cu01-r04)

## Execution Checklist
1. [Inspect] Confirm export_ready is already present in available_outputs from starting_stock
2. [Install Preview] Execute install_preview to produce preview_ready
3. [Install Print] Execute install_print to produce print_ready
4. [Verify] Ensure all three required outputs (export_ready, preview_ready, print_ready) are present in available_outputs
5. [Submit] Execute submit_installation when all required outputs are confirmed

## Cautions
- Do not reinstall Export as it's already present in starting_stock
- Verify no hidden dependencies exist for Preview/Print installation
- Submit only when all three required outputs are explicitly confirmed
- Installation attempts consume work units and calls - avoid redundant operations

Current observations and environment feedback always override this skill.