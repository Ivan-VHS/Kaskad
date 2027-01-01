# HYR replay format — exact arithmetic profile v1

## Integer encoding

All encoded integer fields use fixed-width little-endian bytes. For an unsigned integer of width n, byte i is the value shifted right by 8*i and masked with 0xff. No native struct layout, compiler padding or host endianness is part of the format.

For a signed 16-bit axis, encode its two's-complement bit pattern as uint16 little-endian. Decode uint16 x with:
- x <= 32767: signed value is x;
- x >= 32768: signed value is x - 65536.

No floating-point conversion occurs in the replay codec.

## Size equation

Let F be the input-frame count and C the checkpoint count.

payload_bytes = 28*F + 16*C

total_bytes = 96 + payload_bytes

Both F and C are bounded by 65,536. The implementation must check every addition/multiplication before using the result as a pointer offset or buffer length. For the maximum counts, the payload is bounded by 2,883,584 bytes and the full envelope by 2,883,680 bytes.

## CRC32

HYR v1 uses reflected CRC-32/ISO-HDLC:
- reflected polynomial: 0xEDB88320;
- initial register: 0xFFFFFFFF;
- each byte is XORed into the low register byte;
- each of eight bit steps shifts right and conditionally XORs the polynomial;
- final result is bitwise complement.

The CRC covers header bytes [0, 92) followed by the payload. It excludes the 4-byte CRC field itself. CRC32 is not a cryptographic hash, MAC, signature or identity proof.

## Ordering invariants

- Frame ticks are strictly greater than initial_tick.
- Frames are ordered by ascending (tick, player_id).
- Player ID is in [0, 7].
- Per-player sequence is positive and strictly increasing.
- No player has two frame records for the same tick.
- Checkpoint ticks are strictly increasing and greater than initial_tick.

## Cross-implementation property set

A second implementation should compare byte-for-byte output for identical logical inputs, then test decode/encode round-trip identity. Property tests should include signed axis extrema (-32768, 32767), zero frames/checkpoints, maximum accepted counts, count overflow, duplicate frame keys, decreasing sequence, malformed header lengths, extra trailing bytes and single-bit corruption.

The profile states exact encoding rules; it does not claim a formal proof of compiler equivalence, full-domain model checking or measured throughput.