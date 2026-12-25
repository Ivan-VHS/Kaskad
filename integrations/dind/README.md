# Kaskad × DIND Motion Studio — camera calibration hand-off

**Status:** optional versioned data contract; Kaskad does not currently provide a live camera-calibration exporter through this integration.

Kaskad remains the owner of exact mathematical records, assumptions, evidence and source provenance. DIND may import a reviewed calibration record to initialize a camera model for a scene.

## Contract

The [camera-calibration.v1.json](camera-calibration.v1.json) contract describes camera intrinsics, extrinsics, coordinate conventions, units, provenance and review status. It requires the source to state whether extrinsics are camera-to-world or world-to-camera; DIND must not guess or silently invert them.

## Scientific integrity

A calibration record is not an artistic lens profile, a proof of scene reconstruction, or a certification of physically correct lighting and materials. Uncertainty, units, source revision and review status must travel with the data. Missing values remain unknown.

Kaskad computations or finite tests must not be promoted to formal proof unless the corresponding research record explicitly establishes that status.

## Activation

This PR adds only the schema and hand-off boundary. A live adapter and real calibration dataset are not included.
