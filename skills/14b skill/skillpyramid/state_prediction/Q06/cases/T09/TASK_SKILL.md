# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for queue transformations after key presses in instance Q06, based on color inspection and position branching (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the key's inspected color (K1→G, K2→B, K3→R)
2. Locate both cards of that color in the queue
3. Determine the position case (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the key-specific rearrangement rule for that case
5. Generate the new queue state using position mappings

## Retrieved Lessons
- From **key-color-branch-rearrangement-rules**: 
  - Key-branch permutations are deterministic and must be applied based on observed rules
  - Unobserved branch rules should not be assumed without evidence
- From **state-prediction-q06-h13**:
  - K1 (G) with SPLIT case: Swap positions 4 and 6
- From **state-prediction-q06-h10**:
  - K1 (G) with BOTH_LEFT: Rearrange as [1,3,4,5,6,2]
  - K1 (G) with BOTH_RIGHT: No explicit rule (unresolved)

## Execution Checklist
1. Confirm key and inspected color (K1→G)
2. Locate both G cards in the queue:
   - Current queue: [B44, R61, R88, G38, B82, G29]
   - G cards at positions 4 (G38) and 6 (G29)
3. Determine position case:
   - Both G cards in positions 4-6 → BOTH_RIGHT
4. Apply K1 (G) rule for BOTH_RIGHT:
   - No explicit rule in retrieved skills, but h13's SPLIT rule (swap 4 and 6) may be applied by analogy
   - Result: Swap positions 4 and 6 → [B44, R61, R88, G29, B82, G38]

## Cautions
- No explicit rule exists for K1 (G) with BOTH_RIGHT in retrieved skills
- Applying h13's SPLIT rule (swap 4 and 6) is an assumption
- Unobserved rules may lead to incorrect predictions
- Always validate against environment feedback if available

Current observations and environment feedback always override this skill.