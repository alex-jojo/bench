# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the front-to-back order of six distinct cards after one specified key press. Distinguish a prediction supported by the records from alternatives the records cannot resolve.

## Possible Strategies
Classify the case from the pre-press queue, then compare candidate rearrangements against recorded transitions for that key and case in the same instance. If compatible rules yield the same order for the current layout, give that order without claiming the underlying rule is unique. If they diverge, give the conditional outcomes and identify the evidence needed to distinguish them.

## Retrieved Lessons
In Q01, the recorded K2 BOTH_RIGHT layouts have blues at positions (4,5) or (4,6), and the card in position 4 moves to the front. Two rules fit those records: move the card in position 4, or move the earlier blue. Both preserve the relative order of the other cards. The records do not cover blues at (5,6), where the two rules select different cards.

## Execution Checklist
1. Read the full card IDs in front-to-back order and identify the specified key’s inspection color: K1 inspects red, K2 blue, and K3 green.
2. Locate both cards of that color. Use BOTH_LEFT for positions 1–3, BOTH_RIGHT for positions 4–6, and SPLIT for one in each half. Recompute the case from the current queue each time.
3. Match the instance, key, and case to the evidence. Check the exact position pair before treating a recorded rearrangement as a unique prediction.
4. Apply each still-plausible rearrangement in reasoning only. Verify that every original ID occurs exactly once and that moving one card preserves the order of all others.
5. For the supplied Q01 queue, K2 finds blues in positions 5 and 6, so the case is BOTH_RIGHT. Moving position 4 gives **R46 R67 G63 G90 B93 B91**. Moving the earlier blue gives **B93 R67 G63 G90 R46 B91**. Neither is uniquely established; a recorded Q01 K2 transition with blues in positions (5,6) would distinguish these candidates.

## Cautions
A consistent rule for a key and case need not use a fixed source position. Do not borrow a rule from another key, case, or instance. Numeric suffixes do not affect behavior, but exact IDs matter in the output. With one submission and no executable actions supplied, do not rely on trial presses or present an unsupported choice as confirmed.

Current observations and environment feedback always override this skill.