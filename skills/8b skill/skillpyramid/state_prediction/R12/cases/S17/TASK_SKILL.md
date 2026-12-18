# Button Edit Track Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the relationship type (direct/indirect/disconnected) of the inspection pair before a button press based on current track state and button edit rules.

## Possible Strategies
1. Check if the inspection pair track exists directly
2. Determine if stations are connected via other tracks (indirect)
3. Apply button-specific edit rules from retrieved skills
4. Classify relationship based on pre-press state

## Retrieved Lessons
- **K1 (AB) edit rules**: 
  - Direct relationship → remove AB (state-prediction-r12-h09)
  - Indirect relationship → add AB (state-prediction-r12-h20)
  - Disconnected → add AE (state-prediction-r12-h07)
- **Relationship classification**: 
  - Direct: Track exists between stations (state-prediction-r12-h02)
  - Indirect: Connected via other tracks
  - Disconnected: No route exists

## Execution Checklist
1. **Verify current tracks**: Confirm AB exists in before state
2. **Check direct connection**: AB is explicitly listed in current tracks
3. **Determine relationship**: Since AB exists directly, relationship is "direct"
4. **Apply edit rule**: For K1 with direct relationship, track AB will be removed

## Cautions
- Assumes button edit rules are deterministic
- Requires accurate initial track state observation
- The same button can have different effects based on current relationship state

Current observations and environment feedback always override this skill.