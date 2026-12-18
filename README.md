# Explainable job search

A Python assistant that ranks job listings against a candidate profile and shows the evidence behind each match. It also checks whether a proposed application claim goes beyond what the candidate has documented.

[View a sample report](job_searcher_ai/examples/match_report.md) · [Explore the matching code](job_searcher_ai/src/job_searcher/matching) · [Configure job discovery](job_searcher_ai/docs/usage.md)

## What the demo catches

[Jordan Lee](job_searcher_ai/examples/sample_candidate_profile.md) is considering a [computer vision role](job_searcher_ai/examples/sample_job_description.txt). Jordan deployed inference services in Docker. Can they claim they deployed FastAPI and RAG applications?

| Question | Evidence from the profile | Offline result |
| --- | --- | --- |
| Has Jordan used PyTorch? | Built object detection pipelines in Python and PyTorch | Strong match |
| Has Jordan deployed FastAPI and RAG applications? | The deployment entry mentions Docker, with no reference to FastAPI or RAG | Unsupported claim |
| Has Jordan done image classification? | Developed classification prototypes for industrial quality checks | Flagged for manual review |

The last row shows why the report includes source excerpts. Word overlap can give a short requirement a low score against a longer sentence, even when the sentence contains the answer. The matcher now sends explicit mentions with low similarity to manual review.

## Try it locally

Use Python 3.11 or newer in a virtual environment. From the repository root, run

```sh
cd job_searcher_ai
python -m pip install -e ".[ui]"
python -m streamlit run app.py
```

Choose **Load fictional example** and **Evaluate match**. Open **Inspect Requirement Evidence** to review the excerpts. Under **Check Application Claims**, select **Check claims**. Offline mode is on by default and requires no model download or API key.

For the same example from the command line, run these commands inside `job_searcher_ai`. The base install is sufficient.

```sh
python -m pip install -e .
job-searcher --config config/demo.yaml explain-match --profile examples/sample_candidate_profile.md --job examples/sample_job_description.txt --claims examples/sample_claims.txt
```

Open `outputs/demo/explainable_match_report.md` to review the result or use the JSON file alongside it for further analysis.

## How it works

![Architecture of the job discovery and evidence matching pipeline](job_searcher_ai/docs/assets/explainable_talent_matching_architecture.png)

- **Discovery** converts public job boards, career pages and local files into a common listing format. The [pipeline](job_searcher_ai/src/job_searcher/pipeline.py) saves intermediate results so searches can resume.
- **Ranking** combines [rules and optional semantic similarity](job_searcher_ai/src/job_searcher/ranking) to prioritize listings. A shortlist limits how many jobs need model review.
- **Single-role analysis** extracts requirements, retrieves profile excerpts and assesses each requirement separately. The [claim checker](job_searcher_ai/src/job_searcher/matching/claim_checker.py) flags statements that need more evidence.

The shortlist score and the requirement score answer different questions. Both are heuristics. The app leaves application decisions and submission to the user.

## Development

From `job_searcher_ai`, install the development and UI extras to run the full suite.

```sh
python -m pip install -e ".[dev,ui]"
python -m pytest -q
```

The [usage guide](job_searcher_ai/docs/usage.md) covers offline batch ranking, public sources, optional models and output files. Review model settings before using personal data. A cloud model configured through Ollama can send profile text off your machine.
