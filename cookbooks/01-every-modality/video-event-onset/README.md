# Video Event Onset Detection (`POST /ground` with `kind: "event"`)

Pinpoint the exact onset timestamp (`onset_t`) when an event begins in a video clip (`data/event.mp4`), rather than scanning for every interval where an object is visible.

## Run

Run with the included 10-second sample clip (`data/event.mp4`, where a red alert square appears at `t = 4.0s`), or pass your own `.mp4` clip and event description:

```bash
python3 run.py
./run.sh

# Or with your own clip:
python3 run.py path/to/clip.mp4 "the person enters the room"
```

## Example output

```text
duration=10.0s  scanned=13 frames  (2340 ms)
  onset_t=4.0s  confidence=0.99
```

## Key parameters

- **`kind: "event"`:** searches for the exact onset timestamp (`onset_t`) of a happening.
- **`coarse_step`:** seconds between coarse scan probes (default `5.0`; set to `1.0` for short clips).
- **`fine_resolution`:** seconds of precision for the onset binary search (default `0.5`).

## How to adapt

- **Longer videos:** Increase `coarse_step` (e.g., `3.0`–`5.0`s) to keep probe count and latency low, while keeping `fine_resolution` at `0.5`s for accurate timestamps.
- **Find presence intervals instead of onset:** Switch `kind` to `"object"` (see [video-find-the-moment](../video-find-the-moment)).
