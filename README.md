# 0x1

Everything lives inside 0x1

Basically we gonna build the get shit done machine from the ground up
will try to make it fully modular

## What this public repo is today

The ambition is a synthetic brain OS and governance framework. The public goal is a small, functioning skeleton, developed in incremental steps as the project gains traction. Today, the public repository contains the foundation documents and one small runnable evidence-shape example. It does not expose a complete OS, runtime or governance engine.

## Explore

- [Goals](0x1/GOALS.md)
- [Roadmap](0x1/ROADMAP.md)
- [Governance posture](0x1/gov/POSTURE.md)
- [Vision](0x1/VISION.md)

## Try the first runnable example

[Offline posture evidence example](examples/posture-evidence/README.md): check the structure of a synthetic claim, command and output record. The example never executes a command or authenticates evidence. A structural pass is not approval or proof.

```sh
cd examples/posture-evidence
python3 posture_manifest_check.py example.json
python3 -m unittest -v test_posture_manifest_check.py
```
