# Devices That Should Be On

- **a** — Always ON.

- **b** — ON if breakout_groups OR remote_attendees. Always OFF. Unresolved — Conflicting evidence exists in cases where breakout_groups is false but remote_attendees is true (e.g., O2, O4), and cases where breakout_groups is true but remote_attendees is false (e.g., O1). The rule 'breakout_groups OR remote_attendees' aligns with the observed rewards but may require further validation against all case outcomes.

- **c** — ON if presentation is true. OFF if presentation is false.

- **d** — ON if remote_attendees is true. OFF if remote_attendees is false.

- **e** — When presentation or training, Include device e (Lectern amplification) when presentation or training is true, as evidenced by reward 1 in scenarios where either was true (e.g., MR07-011). When not (presentation or training), Skip device e (Lectern amplification) when neither presentation nor training is true, as evidenced by reward 0 in scenarios where both were false (e.g., MR07-003).

- **f** — ON if breakout_groups: true. OFF if breakout_groups: false.

- **x** — Skip device x (Background music). The observed reward was 0 in all cases (R04, R20), and no successful task completion included device x. Case outcomes confirm x was never required.

- **y** — Always OFF.
