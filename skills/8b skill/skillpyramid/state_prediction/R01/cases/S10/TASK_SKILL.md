# Track Toggle Classification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the relationship classification between stations in the inspection pair before toggling the track, using established toggle logic.

## Possible Strategies
1. Verify the initial presence/absence of the inspection pair track (CD) in the current map state.
2. Apply the button press effect (toggle CD track) based on inspection_pairs mapping.
3. Classify the connectivity state of the inspected pair before the toggle using track presence and existing routes.

## Retrieved Lessons
- **state-prediction-r01-h03** confirms that in the initial state with tracks [AC, BC, BD, DE], stations C and D are **indirectly connected** through station B (C-B-D).
- **state-prediction-r01-h13** establishes that K2 toggles the CD track, but existing tracks (BC, BD) already provide an indirect path between C and D.
- **state-prediction-r01-h02** emphasizes that classification depends on pre-press track states, not post-toggle effects.

## Execution Checklist
- **Check Initial State**: Confirm CD track is absent from current tracks [AC, AE, BC, BD, BE, CE, DE].
- **Analyze Connectivity**: Verify C and D are connected via BC-BD path.
- **Classify Relationship**: Determine CD is **indirect** (no direct track, but connected through B).
- **Prepare for Toggle**: Note K2 will add CD track, but classification occurs before this change.

## Cautions
- Ensure no other tracks (e.g., BC, BD) influence connectivity beyond the inspection pair.
- Avoid assuming post-toggle states during pre-press classification.
- Verify the absence of CD track in the initial state to prevent misclassification as direct.

Current observations and environment feedback always override this skill.