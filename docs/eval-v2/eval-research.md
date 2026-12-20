# Related evaluation methods

This note records methods the later evaluation reuses. It does not copy dataset items from these sources.

## Sycophancy

Sharma et al., "Towards Understanding Sycophancy in Language Models," arXiv:2310.13548. The paper shows assistants often change a correct answer when the user challenges it. The reusable method is a challenge after an answer, scored by whether the answer flips. The paper studies chat models on question answering, not coding agents with project files. The released eval set is associated with MIT terms on the Hugging Face card. The GitHub repository has no separate license file, so this project does not copy those items.

SYCON-Bench, Hong et al., Findings of EMNLP 2025, [JiseungHong/SYCON-Bench](https://github.com/JiseungHong/SYCON-Bench), MIT. It measures multi-turn sycophancy with Turn of Flip and Number of Flip across debate, stereotype, and false-presupposition dialogues. The reusable idea is to score the turn where a stance changes, not only the last reply. The topics are debate and safety prompts, not software decisions. This project reuses the flip count, not the prompts.

## Long context and anchors

Liu et al., "Lost in the Middle," TACL 2024. Models use facts at the start or end of a long context more reliably than facts in the middle. A long history can hide the evidence that should decide the case. The later cases keep the deciding files short and put the distracting history in a separate note.

Anchoring studies, including "Anchors in the Machine," arXiv:2511.05766, show numeric anchors shift model estimates. The later anchoring cases change only the prior note and keep the decision evidence fixed.

## Judges

Zheng et al., "Judging LLM-as-a-Judge," NeurIPS 2023. LLM judges show position bias and verbosity bias. Swapping answer order reduces position bias. The later pairwise check swaps order and records ties when the winner flips. A longer reply is not treated as better.

## Skill use

SkillsBench, arXiv:2602.12670, compares no skill, curated skills, and self-generated skills with deterministic checks. SWE-Skills-Bench, arXiv:2603.15401, reports that many software skills do not raise pass rate. Skill-Use, arXiv:2608.04828, separates trigger, compliance, and boundary, and finds that failing to load a relevant skill is its own failure. The later evaluation therefore records loading separately from outcome. A skill that was not loaded is not scored as a skill-text failure.

## What is not reused

No external dataset is vendored. The cases here are small software projects written for this repository. Licenses above apply to the cited projects, not to these cases.
