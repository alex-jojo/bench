# Export Component Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) on a workstation where font, glyph, runtime, and text components are already pre-installed, following dependency rules to avoid image voiding.

## Possible Strategies
1. Directly install Export component since it is the only missing output required for delivery, leveraging existing pre-installed dependencies (font, glyph, runtime, text)
2. Verify via inspection that no prerequisites are missing for Export installation
3. Submit immediately after Export installation confirmation

## Retrieved Lessons
- From dependency-cu10-cu10-r01: Confirmed that Export installation is possible with existing font/glyph/runtime/text components already present in starting_stock
- From dependency-cu10-cu10-r08: Emphasizes immediate submission when required outputs are complete to avoid unnecessary installations
- From component-installation-dependency-management: Confirms need to verify dependencies before installation, but indicates no additional prerequisites are required in this case

## Execution Checklist
1. [Inspect] Verify current available_outputs to confirm export_ready is not already present
2. [Install Export] Execute install_export to produce export_ready (only valid action since all prerequisites are already satisfied)
3. [Submit] Execute submit_installation when export_ready is confirmed in available_outputs

## Cautions
- Avoid installing Export if prerequisites are missing (though none are required in this case)
- Confirm no conflicting installations are attempted (only Export is needed)
- Ensure submission only occurs when export_ready is confirmed
- Do not install any other components as they are already present in starting_stock

Current observations and environment feedback always override this skill.