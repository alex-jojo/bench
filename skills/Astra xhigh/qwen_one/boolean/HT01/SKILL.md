# HT01 contract hotel selection

Apply the first matching rule.

1. **Songting Hotel** if the next-morning meeting starts before 09:00 **and** hotel arrival is at or after 22:00 on the booked check-in date (`a AND d`). This includes arrival after midnight for that booked night.
2. **Yunbo Hotel** if the lead guest arrives in the city by train **and** at least two people are traveling (`b AND f`).
3. **Hechuan Hotel** if the stay is at least three nights **and** the lead guest is visiting the city for the first time (`c AND e`).
4. Otherwise choose **Qinglan Hotel**.

**Evidence for precedence.** H12 and H16 confirm that changing a group trip from flight to train can switch Qinglan to Yunbo. H04 and H05 confirm that changing only first-visit status can switch Hechuan to Qinglan. H06 matches both the train-group and long-first-visit rules and rejects Hechuan, placing Yunbo first in that overlap. H10 matches both the early-meeting/late-arrival and train-group rules and rejects Yunbo. H08 also rejects Hechuan where the early-meeting/late-arrival and long-first-visit rules overlap. Songting's priority follows from these exclusions and the four distinct outcomes. H09, H14 and H19 confirm default cases.
