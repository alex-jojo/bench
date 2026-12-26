# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict track state changes from a button press and classify station pair connectivity based on pre-press conditions.

## Possible Strategies
1. Verify existence of the button's assigned track (BE for K3)
2. Analyze pre-press connectivity using existing tracks
3. Determine classification (direct/indirect/disconnected) based on pre-press state

## Retrieved Lessons
- The button press toggles the assigned track (BE for K3)
- Connectivity classification must consider all existing tracks
- Classification is strictly based on pre-press state

## Execution Checklist
- Check if BE track exists in current state (it does not)
- Verify alternative paths: B-D-E (BD and DE tracks exist)
- Classify as indirect (no direct track but connected via D)
- Confirm K3 press adds BE track

## Cautions
- Classification depends solely on pre-press state
- Ensure alternative paths are evaluated using existing tracks
- Button effects depend on current track existence state

Current observations and environment feedback always override this skill.