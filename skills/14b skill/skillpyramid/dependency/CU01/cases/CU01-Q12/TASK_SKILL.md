# Preview and Print Submission Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify component readiness and optimize submission when target outputs are already present in starting stock

## Possible Strategies
Direct submission when required outputs (preview_ready AND print_ready) are confirmed in starting_stock, avoiding redundant installations that would waste work units and risk image void

## Retrieved Lessons
- dependency-cu01-cu01-r14: Confirms starting_stock already contains preview_ready/print_ready
- component-installation-with-dependency-chain: Emphasizes avoiding redundant installations
- dependency-cu01-cu01-r20: Highlights submission timing when outputs are already ready

## Execution Checklist
1. Confirm starting_stock contains both preview_ready and print_ready (already verified in initial observation)
2. Verify no installation prerequisites are missing for these outputs (no dependencies required based on trajectory analysis)
3. Execute submit_installation immediately without any installations

## Cautions
- Installing components that are already ready will void the image and waste work units
- Do not attempt to reinstall preview or print components
- Submission should occur immediately when required outputs are confirmed

Current observations and environment feedback always override this skill.