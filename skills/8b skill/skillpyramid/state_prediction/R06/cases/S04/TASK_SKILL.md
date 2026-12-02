# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and classification of an inspection pair after pressing a button, considering track toggles and connectivity changes.

## Possible Strategies
1. **Verify Current Track State**: Check if the inspection pair's track (CD for K2) exists in the current map.
2. **Apply Button Toggle**: Toggle the CD track based on the button's effect (remove if present, add if absent).
3. **Reassess Connectivity**: Determine the classification (direct/indirect/disconnected) based on the updated track state and existing routes.

## Retrieved Lessons
- **Track Toggle Mechanism**: Pressing K2 toggles the CD track. Since CD is present initially, it will be removed.
- **Connectivity Classification**: Direct connections override indirect paths. If the track exists, classification is "direct" regardless of alternative routes.
- **State Evaluation Framework**: Prioritize direct track presence for classification, then check indirect connectivity if no direct track exists.

## Execution Checklist
- **Current Track Verification**: Confirm CD is present in the initial tracks (`before` state includes CD).
- **Toggle Application**: Remove CD track after pressing K2.
- **Classification Decision**: Before pressing, CD has a direct track → classify as "direct".

## Cautions
- **Pre-Press State Dependency**: Classification depends solely on the state before the button press.
- **Direct Track Priority**: A direct track always overrides indirect connectivity in classification.
- **Track Removal Impact**: Removing CD will alter connectivity for pairs relying on it (e.g., C-D routes).

Current observations and environment feedback always override this skill.