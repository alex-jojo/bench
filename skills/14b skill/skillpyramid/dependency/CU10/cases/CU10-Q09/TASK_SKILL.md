# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Preview and Print) while leveraging existing Export readiness to fulfill the required output of export_ready AND preview_ready AND print_ready.

## Possible Strategies
1. Verify current state using inspect to confirm existing readiness
2. Install only missing components (Preview and Print) in optimal order
3. Submit when all required outputs are explicitly ready

## Retrieved Lessons
- From "component-installation-dependency-management": Always verify prerequisites before installation and submit only when all required outputs are explicitly ready
- From "dependency-cu10-cu10-r06": Confirm components are not already present in starting_stock before attempting installation
- From "dependency-cu10-cu10-r01": Respect installation sequences that build on foundational components like runtime_ready

## Execution Checklist
1. [Inspect] Confirm current available outputs to verify existing readiness of export_ready
2. [Install Preview] Execute install_preview if preview_ready is not already present
3. [Install Print] Execute install_print if print_ready is not already present
4. [Submit] Use submit_installation only when all three required outputs (export_ready, preview_ready, print_ready) are explicitly listed in available_outputs

## Cautions
- Do not reinstall export_ready as it is already present in starting_stock
- Verify work_units availability before each installation attempt
- Submit only when all three required outputs are explicitly confirmed
- Installation order may impact resource efficiency - prioritize components with no dependencies first

Current observations and environment feedback always override this skill.