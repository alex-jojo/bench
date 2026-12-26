

## Hotel Selection Rules
- **Train Arrival**: If the lead guest's final intercity leg is a train (including high-speed or conventional passenger trains), select **Yunbo Hotel**.
- **Flight After 22:00**: If the final intercity leg is a flight and arrival is at or after 22:00 on the check-in date, select **Songting Hotel**.
- **Flight Before 22:00**: If the final intercity leg is a flight and arrival is before 22:00 on the check-in date, select **Qinglan Hotel**.
- **First Visit**: If this is the lead guest's first visit to the destination city (e is true), select **Qinglan Hotel**.

## Condition Evaluation Order
Always evaluate conditions in this sequence: a → b → c → default. Use the first true condition to select the hotel.

## Condition-to-Hotel Mapping
- Condition a (early meeting) → Songting Hotel
- Condition b (train arrival) → Yunbo Hotel
- Condition c (3+ nights) → Hechuan Hotel
- Default → Hechuan Hotel

## Arrival Time Cutoff Rule
For condition d: arrivals at or after 22:00 on the check-in date (including 22:00 itself and times on the following day) are considered true. Any arrival before 22:00 (e.g., 21:59) is false.
