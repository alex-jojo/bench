# Preview Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) when its dependencies are satisfied, following dependency rules to avoid image voiding.

## Possible Strategies
1. Verify that Layout is already ready from starting_stock
2. Install Preview directly since prerequisites are satisfied
3. Submit immediately after Preview installation completes

## Retrieved Lessons
- From component-installation-dependency-management: Always validate prerequisites via inspect before installation to avoid irreversible image voiding
- From dependency-cu05-cu05-r12: Preview requires Layout to be ready (already satisfied in starting_stock)
- From dependency-cu05-cu05-r05: Some components require runtime dependencies (Runtime is already present in starting_stock)

## Execution Checklist
1. Use inspect to confirm layout_ready is present in available_outputs
2. Execute install_preview since all prerequisites are satisfied
3. Wait for preview_ready to appear in available_outputs
4. Execute submit_installation when preview_ready is confirmed

## Cautions
- Installing Preview without Layout ready would void the image (Layout is already present in starting_stock)
- Always verify dependencies through inspect if uncertain about component relationships
- Work units (11 available) are sufficient for this simple installation sequence
- No other components need installation since required_output is already satisfied by starting_stock components

Current observations and environment feedback always override this skill.