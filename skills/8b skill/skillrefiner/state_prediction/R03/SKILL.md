---
name: r03-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Core Rule
Each button toggles the track corresponding to its inspection pair:
- **K1 toggles AB**
- **K2 toggles CD**
- **K3 toggles BE**

## Exception
When the pre-press relationship of the inspection pair is **indirect**, pressing K1 removes **BE** instead of AB. This is an unresolved condition observed in R03/H06 and R03/H17, but no consistent pattern exists for other buttons.

## Application
1. Identify the inspection pair for the pressed button.
2. Check if the pre-press relationship of the inspection pair is **direct** or **indirect**:
   - If **direct**: Toggle the inspection pair track (add/remove).
   - If **indirect**: For K1, remove **BE**; for other buttons, follow the core rule.
3. All other tracks remain unchanged.

## Key Observations
- **R03/H01**: K1 toggles AB, K2 toggles CD, K3 toggles BE.
- **R03/H06**: K1 removes BE when AB is indirect (conflict with core rule).
- **R03/H17**: K3 toggles BE consistently, but K1's effect is ambiguous.
- **R03/H19**: K3 toggles BE directly; K1 and K2 follow core rule.

Confidence: 0.8