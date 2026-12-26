# Predict Track Modification Based on Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by evaluating the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to that button.

## Possible Strategies
1. Analyze the current track configuration to determine connectivity between stations
2. Classify the inspection pair relationship (direct, indirect, disconnected)
3. Apply rule-based modifications based on the relationship state:
   - Disconnected → Add direct track between the pair
   - Connected (direct/indirect) → Modify network via indirect path or unrelated tracks

## Retrieved Lessons
- From **state-prediction-r09-h10**: When K2 (CD) is in an indirect state (connected via B), pressing K2 adds a track that creates an alternative indirect connection (e.g., AC).
- From **state-prediction-r09-h14**: K2 modifies tracks connected to C or D based on relationship state (adds BD when disconnected, removes CD when direct).
- From **state-prediction-r09-h05**: K2 adds AC when CD is indirectly connected via B or E.

## Execution Checklist
1. **Classify CD relationship**:
   - Check for direct track CD: Not present in current tracks
   - Check for indirect connection: C-B-D (via B) and C-E-D (via E) both exist
   - Relationship is **indirect**
2. **Determine edit**:
   - According to rules, when CD is indirect, K2 adds a track that creates an alternative indirect connection
   - Historical pattern shows adding AC (connecting C to A, which is connected to D via AD)
3. **Apply modification**:
   - Add track AC to the existing map

## Cautions
- Rules are based on observed patterns and may vary in edge cases
- No explicit rule table is provided, so decisions rely on historical patterns
- Ensure the added track does not create unintended connectivity (e.g., AC connects C to A, which is already connected to D)

Current observations and environment feedback always override this skill.