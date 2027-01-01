# Voice pitch-ratio determinism note

For equal-tempered pitch shifting by n semitones, the playback-frequency ratio is r(n) = 2^(n/12).

The Potreby lower-register preset uses n = -3; the higher-register preset uses n = +4. These factors are:

- -3 semitones: approximately 0.8408964152537145.
- +4 semitones: approximately 1.2599210498948732.

The values are irrational in exact real arithmetic. A digital renderer stores a finite-precision approximation, so the profile records the decimal factor and the integer semitone offset as the canonical inputs. Each preset is rendered independently from the same mono source, not by repeatedly pitch-shifting an already shifted output.

Stereo-centred delivery is a separate invariant: after all pitch and texture processing, duplicate the mono signal to two channels. This makes the intended channel relation explicit instead of relying on a pan-law convention.
