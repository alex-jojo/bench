# Track Modification Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1-K3) by applying relationship-based modification rules to the current track configuration.

## Possible Strategies
1. Classify the inspection pair relationship (direct/indirect/disconnected)
2. Apply action-specific rules from observed patterns:
   - K1 (AB): When direct, remove a track connected to A or B
   - K3 (BE): When direct, remove BE or connected tracks
   - K2 (CD): When disconnected, remove tracks connected to C or D
3. Use trajectory H02 and H14 evidence for K1 behavior

## Retrieved Lessons
- From state-prediction-r03-h02: K1 removes tracks connected to A/B when AB is direct (e.g., AD in H02)
- From track-modification-abstract-r03: Edits depend on relationship state and button-specific rules
- From state-prediction-r03-h14: K1 consistently removes tracks connected to A/B when AB is direct

## Execution Checklist
1. Verify inspection pair AB is direct (track AB exists)
2. Identify tracks connected to A (AD, AE) or B (BC, BD, BE)
3. Apply K1 rule: Remove one connected track (prefer AD as per H02 evidence)
4. Maintain all other tracks unchanged

## Cautions
- Rule applies only when AB is direct (track exists)
- Track removal choice may vary by state but AD is most likely based on evidence
- No rule exists for K1 when AB is indirect/disconnected

Current observations and environment feedback always override this skill.