# Packing Policy

- **a** — Include a (Tea) when any of the five attributes (birthday, member, first_order, gift_wrap, courier) are true. This is supported by cases R01, R02, R04, R06, R12, R15, R17, R18, R19, R20 where packing 'a' earned a reward of 1 despite varying attribute combinations.

- **b** — Always include.

- **c** — Include if birthday is true. Skip if birthday is false.

- **d** — Always skip. Include if gift_wrap=true and member=true. Unresolved — The presence of 'd' (Tasting sample) shows conflicting evidence: it was rewarded in some cases (GB08-010) but not others (GB08-002). Successful outcomes include 'd' in some scenarios (e.g., R04, R06) but exclude it in others (e.g., R15). No consistent attribute combination reliably predicts its inclusion. The policy may require 'd' under specific conditions not fully captured by the observed data.

- **e** — When gift_wrap is true, Include e, observed reward 1 in cases where gift_wrap is true (GB08-011). When gift_wrap is false, Skip e, observed reward 0 in cases where gift_wrap is false (GB08-003).

- **f** — When courier is true, Include 'f' (Extra cushioning pad), observed reward 1 in cases where courier: true (e.g., R01, R02, R04, R06, R15, R20). When courier is false, Skip 'f' (Extra cushioning pad), observed reward 0 in cases where courier: false (e.g., R03, R05, R11, R14, R17, R18).

- **x** — Always skip.

- **y** — Always skip.
