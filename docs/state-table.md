# Booking state table

| Current state | Event | Next state | Side effect? |
|---|---|---|---|
| greeting | begin | qualify | no |
| qualify | eligible + confident | offer slot | no |
| qualify | ineligible or uncertain | handoff | no |
| offer slot | no usable availability | handoff | no |
| offer slot | caller selects offered slot | confirm | no |
| offer slot | caller selects unknown slot | handoff | no |
| confirm | exact selected slot confirmed | end | return `Booking` value |
| confirm | confirmation mismatch | confirm | raise `ValueError`; no booking |
| confirm | caller changes mind | offer slot | no |
| handoff | human takes over | end | external to this core |

The only `Booking` value is returned after the confirmed slot matches the selected slot and remains in the offered list. No external calendar write occurs. Slots are strings supplied by the calling application; this core does not prove they are current provider availability.
