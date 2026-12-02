# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and trip details.

## Possible Strategies
1. Evaluate condition a: Check if the meeting starts before 09:00 (false in this case)
2. Evaluate condition b: Determine intercity transport type (flight, so b=false)
3. Evaluate condition c: Confirm 3 consecutive nights stay (true in this case)
4. If all conditions false, use default option

## Retrieved Lessons
- Condition c (3-night stay) takes precedence when true
- Flight arrival excludes train-based selection rules
- First visit (e=true) is relevant but overridden by condition c
- Single traveler (f=false) affects group-based selection criteria

## Execution Checklist
- Check meeting time: 09:30 (a=false)
- Verify intercity transport: flight (b=false)
- Confirm stay duration: 3 nights (c=true)
- Apply condition c selection logic

## Cautions
- Flight arrival rules differ from train-based selections
- Single traveler status affects first visit relevance
- Arrival time (19:30) makes condition d=false
- Always verify current observation against policy conditions

Current observations and environment feedback always override this skill.