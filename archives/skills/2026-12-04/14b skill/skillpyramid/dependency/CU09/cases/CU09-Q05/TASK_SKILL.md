# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring both preview_ready and print_ready outputs, leveraging existing font_ready, glyph_ready, and runtime_ready components.

## Possible Strategies
Install required components in a sequence that satisfies dependencies inferred from prior observations, reusing existing outputs to minimize resource expenditure.

## Retrieved Lessons
- **dependency-cu09-cu09-r11**: Preview installation requires a sequence of components including runtime_ready → glyph_ready → font_ready → text_ready → screen_ready → preview_ready. Existing components (runtime, glyph, font) are already present.
- **sequential-component-installation-pattern**: Verify prerequisites, install missing components in order, and submit only when both required outputs are ready.
- **dependency-cu09-cu09-r08**: Submit immediately after required outputs are ready to avoid unnecessary work-unit expenditure.

## Execution Checklist
1. **Inspect** available outputs to confirm current state (font_ready, glyph_ready, runtime_ready are present; text_ready, screen_ready, preview_ready, print_ready are missing).
2. **Install Text** (`install_text`) to satisfy prerequisite for Preview.
3. **Install Screen** (`install_screen`) to satisfy prerequisite for Preview.
4. **Install Preview** (`install_preview`) once Text and Screen are ready.
5. **Install Print** (`install_print`) directly (no explicit prerequisites confirmed in current context).
6. **Submit** (`submit_installation`) when both preview_ready and print_ready are in available_outputs.

## Cautions
- Do not install components with unverified prerequisites (e.g., Print may require unlisted dependencies).
- Monitor work_units to avoid exhaustion (4 units consumed in this plan, leaving 7).
- Avoid redundant installations (e.g., skipping Text/Screen if they are not actual prerequisites for Preview).

Current observations and environment feedback always override this skill.