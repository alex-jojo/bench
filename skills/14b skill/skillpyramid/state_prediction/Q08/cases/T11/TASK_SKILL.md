# Queue Transformation for K3 Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deterministic queue rearrangement when pressing K3 (blue) with a SPLIT position case (one blue card in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify blue cards in the queue
2. Verify SPLIT position case (one in first half, one in second half)
3. Apply K3's SPLIT rearrangement rule: rotate the entire queue right once

## Retrieved Lessons
- From `state-prediction-q08-h05`: K3 (B) - SPLIT case requires rotating the entire queue right once (last element moves to front, others shift right)
- From `state-prediction-q08-h20`: Confirmed that K3 split case involves moving the rightmost blue card to front and shifting others

## Execution Checklist
1. Locate both blue cards in the queue
2. Confirm one is in positions 1-3 and the other in 4-6
3. Apply rotation: move last card to front, shift all others right
4. Verify new queue matches expected pattern

## Cautions
- Rule applies only to K3 with SPLIT case
- Assumes consistent rotation rule across all SPLIT cases
- No evidence for K3's BOTH_LEFT/BOTH_RIGHT behavior in this instance

Current observations and environment feedback always override this skill.