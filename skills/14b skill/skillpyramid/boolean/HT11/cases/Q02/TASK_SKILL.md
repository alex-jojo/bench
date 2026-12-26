# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on a company's travel policy, which evaluates trip attributes in a predefined order of conditions.

## Possible Strategies
Evaluate three ordered conditions derived from trip facts (a-f) in sequence. Map the first true condition to a specific hotel using lower-level rules. If all conditions are false, apply the default hotel selection.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Evaluates conditions based on lead guest's trip attributes, ensuring strict order of evaluation (a → b → c → d → e → f).
- **HT-ht11-h17**: Confirms that condition **a** (early meeting) can override other conditions but may not map to **Yunbo Hotel** in all cases.
- **HT-ht11-h09**: Suggests a condition order where **a** → **d** → **b**, with **a** mapping to **Yunbo Hotel** if true.

## Execution Checklist
1. **Parse trip facts**:
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in (true if 08:30).
   - **b**: Final intercity leg is a train (true for high-speed train).
   - **c**: Booking covers ≥3 consecutive nights (true for 3 nights).
   - **d**: Arrival at or after 22:00 on check-in date (false for 19:30).
   - **e**: First visit to the city (true).
   - **f**: At least two travelers (true).

2. **Evaluate conditions in order**:
   - **Condition 1**: If **a** is true (meeting at 08:30), select hotel based on **a** (e.g., **Yunbo Hotel** per HT-ht11-h09).
   - **Condition 2**: If **a** is false, check **d** (arrival after 22:00). If true, select hotel based on **d** (e.g., **Hechuan Hotel** per HT-ht11-h09).
   - **Condition 3**: If **d** is false, check **b** (train arrival). If true, select hotel based on **b** (e.g., **Qinglan Hotel** per HT-ht11-h09).

3. **Default selection**:
   - If all conditions are false, default to **Songting Hotel**.

## Cautions
- **Condition order is critical**: Only the first true condition determines the hotel selection.
- **Mapping ambiguity**: Some retrieved skills suggest conflicting hotel mappings (e.g., **a** may not always map to **Yunbo Hotel**).
- **Arrival time cutoff**: **d** is false for arrivals before 22:00 (e.g., 19:30).
- **Default hotel**: Only used if all conditions are false.

Current observations and environment feedback always override this skill.