# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Specifies the tank level changes when a valve opens based on the comparison between its connected tanks (HIGH/LOW/EQUAL). Changes affect both directly connected tanks and potentially non-connected tanks as observed in the trajectory data.

## Possible Strategies
1. Identify the valve to open (V3) and its connected tanks (C & D)
2. Compare the current levels of connected tanks (C=7 vs D=2) to determine the comparison state (HIGH)
3. Apply V3's fixed change rules for HIGH comparison:
   - C increases by 1
   - D increases by 1
4. Clamp all tank levels to zero if negative after changes

## Retrieved Lessons
- Valve V3 (C & D) modifies levels based on comparison between C and D:
  - HIGH (C > D): C increases by 1, D increases by 1
  - LOW (C < D): D increases by 1
  - EQUAL (C == D): No change
- Changes apply simultaneously to all affected tanks
- Tank levels cannot go below zero

## Execution Checklist
- Verify connected tanks for V3: C=7, D=2
- Confirm comparison result: HIGH (7 > 2)
- Apply V3's HIGH rule: C=7+1=8, D=2+1=3
- Maintain unchanged tanks: A=8, B=7
- Ensure all levels are non-negative: [8,7,8,3]

## Cautions
- Assumes valve effect rules are correctly defined in retrieved skills
- Requires accurate initial level comparison
- No other valves are active during this operation

Current observations and environment feedback always override this skill.