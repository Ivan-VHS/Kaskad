# Potreby audio timebase arithmetic v1

## Exact ratio

The uploaded Potreby soundtrack assets are 48,000 Hz stereo MP3 sources.
Potreby's authoritative combat simulation runs at 60 ticks per second.

```text
48,000 audio sample-frames / second
÷ 60 simulation ticks / second
= 800 audio sample-frames / simulation tick
```

The quotient is exact. If a future typed event cue needs a sample-domain
anchor, its nominal reference position can be represented as:

```text
sample_frame = simulation_tick * 800
```

Use a sufficiently wide unsigned integer and check multiplication overflow
before converting a tick to a sample-frame index.

## Boundary

This arithmetic is a conversion relationship, not a mandate to lock
background music to the combat clock. The MP3 soundtrack is continuous
presentation playback, delegated to the external player. It must not be
resampled or stepped once per combat tick, and audio callbacks must never
drive simulation advancement.

The relationship does not establish codec delay, encoder priming, decoder
latency, loop-point alignment or acoustic synchronization. Those require
separate measurements in VentuSample.