# IRON SHIFT 2.4.0

Three-stage robot FPS, included in あそびのにわ. No runtime library downloads or paid services.

- iPad and phones: move with the left stick, drag on the right side for the view, and hold the separate fire button. Each touch has independent capture; release, interruption and rotation clear inputs. Landscape recommended. An optional legacy direction pad remains available.
- Desktop controls, stages, scoring, hitboxes, weak points and fight rules are unchanged.
- Enemy meshes have additional type-specific armor layers, rails, vents, fasteners, wiring and light housings. Geometry is batched by material; lightweight mode keeps shadows off.
- “Factory Pulse” is an original 40-second instrumental loop. Playback starts after the game starts; BGM has an independent on/off control. Effects and Japanese voice remain separate.
- Run `node iron-shift/test-controls.cjs` for JavaScript syntax, simulation, touch and music lifecycle checks. Three.js is distributed with its bundled MIT notice and `LICENSE-three.txt`.
- Rebuild the score with `python iron-shift/compose-score.py /tmp/iron-shift-score.wav` (NumPy), then encode that WAV to MP3 with FFmpeg (96 kb/s).
