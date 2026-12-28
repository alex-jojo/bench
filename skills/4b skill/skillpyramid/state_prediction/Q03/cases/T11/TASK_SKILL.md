# Color-Based Queue Rearrangement (K3 Split)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case, focusing on rearranging B-colored cards when they are split between the queue halves.

## Possible Strategies
1. Identify the two B cards in the current queue.  
2. Determine if they are split (one in positions 1–3, one in 4–6).  
3. Apply the SPLIT case rule for K3 (B): swap the left B card with the fifth card (position 5).  
4. Generate the new queue state after the rearrangement.

## Retrieved Lessons
- **Key Press Rules (K3-B SPLIT):** Swap the left B card with the fifth card (position 5).  
- **Color-Based Logic:** B cards are rearranged to consolidate into the same half when split.  
- **Queue Consistency:** The six card IDs must remain unchanged, only their positions are altered.

## Execution Checklist
1. **Locate B Cards:** Check positions 1–6 for both B-colored cards.  
   - Current queue: R27 (1), G45 (2), B55 (3), R55 (4), G99 (5), B12 (6).  
   - B cards are at positions 3 (B55) and 6 (B12) → SPLIT case.  

2. **Apply SPLIT Rule:** Swap the left B card (position 3) with the fifth card (position 5).  
   - After swap: position 3 becomes G99, position 5 becomes B55.  

3. **Generate New Queue:**  
   - New queue: R27, G45, G99, R55, B55, B12.  

4. **Verify Consistency:**  
   - B cards are now at positions 5 and 6 (BOTH_RIGHT).  
   - All six card IDs are preserved.  

## Cautions
- The SPLIT case rule applies only when B cards are split between halves.  
- Ensure the same key and case always use consistent rearrangement rules.  
- If B cards are both in the same half, use BOTH_LEFT/BOTH_RIGHT rules instead.  

Current observations and environment feedback always override this skill.