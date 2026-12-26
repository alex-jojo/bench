# Preview Installation Sequence Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview component (preview_ready) for workstation delivery using validated component installation sequence management

## Possible Strategies
Follow the validated sequence: Ensure screen_ready is installed before preview_ready, leveraging component installation sequence management for prerequisite validation

## Retrieved Lessons
- From dependency-cu07-cu07-r11: Preview requires a validated sequence including screen_ready as a prerequisite
- From dependency-cu07-cu07-r12: Preview installation requires explicit validation of all prerequisites through sequence management

## Execution Checklist
1. [inspect] Verify current available_outputs status
2. If screen_ready is missing:
   - [install_screen] Install Screen component to achieve screen_ready
3. [install_preview] Install Preview component to achieve preview_ready
4. [submit_installation] Submit when preview_ready is confirmed in available_outputs

## Cautions
- Installing preview_ready without screen_ready will void the image
- Must verify screen_ready is present before attempting preview installation
- Work units are limited (11 available) - prioritize efficient installation sequence
- Cannot reinstall components already in available_outputs
- Submit only when preview_ready is confirmed

Current observations and environment feedback always override this skill.