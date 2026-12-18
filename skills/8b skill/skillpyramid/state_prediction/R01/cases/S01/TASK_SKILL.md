# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing inspection pair relationships and applying toggle rules.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K2 → CD)
2. Check pre-press track presence using the current track configuration
3. Apply the toggle rule for the button (remove CD since it's present)
4. Predict new track map and connectivity classifications

## Retrieved Lessons
- **K2 (CD) Toggle Rule**: Removes the CD track if present (confirmed by state-prediction-r01-h05)
- **Pre-Press Classification**: Direct connection if track exists (state-prediction-r01-h14)
- **Connectivity Analysis**: Requires checking alternative routes after track removal (state-prediction-r01-h02)

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BD, CD, CE
- **Button Action**: K2 (CD toggle)
- **Pre-Press Check**: CD is present → direct relationship
- **Post-Press Edit**: Remove CD track
- **New Tracks**: AB, AC, AD, AE, BD, CE
- **Post-Press Connectivity**: C and D remain connected via A (AC-AD) → indirect relationship

## Cautions
- Assumes consistent toggle behavior for same button/relationship pair
- Requires accurate initial track observation
- Connectivity analysis depends on complete track configuration

Current observations and environment feedback always override this skill.