# Two rings, one spectrum

**JSP-001035 · [MathDB #389103](https://mathdb.com/p/r028ffa4c1a3) · Exposition · [v1.0.0](https://github.com/YuqiM/Anderson-TwoRings/releases/tag/v1.0.0)**

Take two almost identical clean rings. One detector reading diverges as the detector sharpens. The other one vanishes. Make the rings large first and both approach the same answer in the sharp limit.

[Read the illustrated essay](Essay.pdf) · [Watch or download the 1:59 film](https://raw.githubusercontent.com/YuqiM/Anderson-TwoRings/v1.0.0/Film.mp4) · [Offline lab](Lab.html) · [Lean exercises](Lesson.lean)

## Run the experiment

Download the [edition as a ZIP](https://github.com/YuqiM/Anderson-TwoRings/archive/refs/tags/v1.0.0.zip), extract it, and open Lab.html in a modern browser. No network connection or installation is needed. Set c to 4. Compare width c/N with c/√N. Try to predict the product of the two limits in the first experiment.

The [English transcript](narration.txt) and [WebVTT captions](Film.en.vtt) accompany the narrated film. It also has visible subtitles. Publication time in UTC is recorded on the GitHub release.

## Scope and credit

OpenAI, [Absolutely Continuous Spectrum for Weak-Disorder Anderson Models in Dimensions at Least Three](https://github.com/openai/math/tree/main/preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026) and [Yao Xu’s Lean development](https://github.com/cadamcat/anderson-ac-lean4). The essay distinguishes positive average response from samplewise absolute continuity.

The full result is presented as an external claim. These materials seek Exposition credit only and make no claim to the original solution, a full formalization, independent validation, peer review, committee selection or an award. Further references are on page five.

**Checked here.** The algebra of the resolvent normalization, parity, geometric correction and reciprocal factors. The lab compares 2,400 finite sums to the closed formula at tolerance 1e−10. The clean one-dimensional example illustrates a limit issue.

## Reproduce the checks

With elan, Git, curl, Python 3, Node.js 20+ and GNU coreutils installed, run these commands from the repository root.

```bash
sha256sum -c SHA256SUMS
lake exe cache get $(awk '/^import Mathlib[.]/{print $2}' Lesson.lean | sort -u)
bash verify.sh
```

The Lean toolchain and Mathlib revision are pinned. The verifier builds Lesson, reruns Lean with warnings as errors, compares [the axiom report](axioms.txt) for all 8 named theorems against the expected record and allows only propext, Classical.choice and Quot.sound. It then runs the calculation tests and an initial render with a mock canvas. For just the lab, run `node test.cjs`.

For optional media rebuilds use a separate copy. Run pdfLaTeX twice on [Essay.tex](Essay.tex) with Latin Modern, TikZ, fancyhdr and the indicated packages. The [renderer](make_film.py) uses Pillow, FFmpeg, DM Sans, Fraunces and DejaVu Sans. Set FONT_ROOT to the parent of the font directories shown in the script. The default render overwrites Film.mp4 with a silent captioned cut. To include narration give it a text file with the paths of two consecutive 56-second WAVs. Voice stems are excluded. Checksums identify the published files.

## Authorship and reuse

Yuqi Meng initiated the project, chose the Exposition track and directed publication. ChatGPT generated the mathematical exposition, examples, Lean exercises, software, tests, diagrams and film with synthetic narration. The verification described here is internal.

Code is distributed under [Apache 2.0](LICENSE). Original explanatory text, figures and film are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Third-party work retains its own terms.
