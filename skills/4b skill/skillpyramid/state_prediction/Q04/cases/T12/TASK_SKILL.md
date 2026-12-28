# Predict Green Split Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with SPLIT case, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify Green cards in the current queue.  
2. Confirm SPLIT case (one Green card in left half, one in right half).  
3. Apply K2/SPLIT rule: swap second and fourth cards.  

## Retrieved Lessons
- **K2 (G) - SPLIT**: Swap second and fourth cards (as observed in trajectory H05).  
- **K2 (G) - SPLIT**: No other rules are explicitly defined in tested scenarios.  

## Execution Checklist
1. **Locate Green cards**:  
   - Current queue: [G45, R64, B95, G34, B37, R89].  
   - Green cards at positions 1 (G45) and 4 (G34) → SPLIT case.  

2. **Apply K2/SPLIT rule**:  
   - Swap second (R64) and fourth (G34) cards.  
   - New queue: [G45, G34, B95, R64, B37, R89].  

3. **Verify**:  
   - Green cards are now at positions 1 and 2 (left half).  
   - Queue matches expected rearrangement per K2/SPLIT rule.  

## Cautions
- Rule applies to this specific trajectory (H05).  
- Untested scenarios (e.g., other SPLIT cases for K2) may require alternative tactics.  
- Current environment feedback always overrides this skill.