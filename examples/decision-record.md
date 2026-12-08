# Moved the signature step to the end of the handover

An invented example, written with the `decision-record` skill. Details were changed for confidentiality: the employer is described as a European logistics software company, and no internal figures are given.

## Context

Drivers confirm a delivery on a phone, usually outdoors and often in gloves. The handover asked for a signature first, then a photo, then notes. Support tickets and two ride-alongs showed drivers abandoning the photo when the signature failed in rain. I led design. A researcher joined the ride-alongs, and the engineering lead set the technical limits.

## Options

1. **Keep the order and enlarge the signature area.** Cheapest to build. It did not help in rain, which was the failure we had actually seen.
2. **Replace the signature with a typed name.** Fastest for drivers. Legal had not agreed that a typed name was sufficient proof in every country we served.
3. **Move the signature to the end and save the photo and notes first.** A failed signature would no longer lose the rest. It needed a change to how drafts were stored, which engineering estimated at two weeks.

## Decision

Option 3. I chose it, with the engineering lead's agreement. The reason that carried it was that a delivery with a photo and no signature can still be resolved by support, and a delivery with neither cannot.

## What happened

It shipped. Support told us the "no proof" tickets fell. I no longer have the figure and will not estimate it. One thing went badly: drivers on older phones saw a delay when the draft saved, and we had not tested on those devices.

## What I would do now

Test on the oldest supported phone before agreeing the order. I would also push harder on option 2 with legal, country by country, because it was the better experience.
