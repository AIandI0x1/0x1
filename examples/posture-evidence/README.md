# Offline posture evidence example

A tiny, dependency-free example of the public [`0x1/gov/POSTURE.md`](https://github.com/AIandI0x1/0x1/blob/7e6b97806f47ec7ce041961b2e98125231328b28/0x1/gov/POSTURE.md) contract: a record names a claim, a command, and its printed output. The included `example.json` is synthetic; it does not describe a real change or run.

```sh
python posture_manifest_check.py example.json
python -m unittest -v test_posture_manifest_check.py
```

The CLI checks only that the JSON object has non-empty text for `claim`, `command`, and `output`. It never runs the command, checks whether it ran, authenticates the output, establishes authority, or proves that the claim is true. A structural pass is not approval or proof.
