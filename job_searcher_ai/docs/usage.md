# Job Searcher usage guide

Run commands from `job_searcher_ai` after installing the package with `python -m pip install -e .` in a Python 3.11+ virtual environment. Run `job-searcher --help` for the command list.

## Rank local listings offline

The demo configuration reads fictional jobs from `data/manual_jobs.json`. Run each stage in order to see what it produces.

```sh
job-searcher --config config/demo.yaml ingest-profile --input examples/sample_candidate_profile.md
job-searcher --config config/demo.yaml generate-queries
job-searcher --config config/demo.yaml search-jobs
job-searcher --config config/demo.yaml rank-jobs
job-searcher --config config/demo.yaml report
```

Inspect `outputs/demo/top_matches.md` for the shortlist, `jobs_ranked.csv` for comparisons and `search_report.md` for source counts. For one role, use `explain-match` as shown in the repository README. It writes a separate requirement assessment and flags unsupported claims.

## Search public boards

Copy `config/settings.yaml` to `config/local.yaml`. Review locations, keywords, source toggles, board names, model settings and output directories. Keep private inputs outside version control. Reports and intermediate JSON can contain full profile text.

```sh
job-searcher --config config/local.yaml run-all --input examples/sample_candidate_profile.md
```

This workflow includes network-based board discovery. For offline work use the individual stages above. To resume a public search after discovery, add `--start-from search-jobs` to the run-all command. Reuse the same configuration and output directory.

## Optional components

| Component | Setup |
| --- | --- |
| Ollama | Install Ollama, pull the model named in your YAML and enable `ollama.enabled`. Check the host and whether the model runs locally. |
| Semantic similarity | Install `python -m pip install -e ".[embeddings]"` and set `embeddings.enabled` to true. The first run may download model weights. |
| Browser rendering | Install `python -m pip install -e ".[browser]"` and run `python -m playwright install chromium`. |
| Streamlit | Install `python -m pip install -e ".[ui]"` and run `python -m streamlit run app.py`. Clear **Offline mode** to use `config/settings.yaml` or the file specified by `JOB_SEARCHER_CONFIG`. |

## Custom career pages

Enable `sources.toggles.custom_career_pages` and add entries to `sources.custom_career_pages`. Restrict each entry to relevant job URLs. Check the source's access rules and verify the selectors against the current page.

```yaml
sources:
  toggles:
    custom_career_pages: true
  custom_career_pages:
    - name: Example careers
      company: Example
      url: https://example.com/careers
      include_url_patterns: ["/careers/jobs/"]
      max_pages: 20
      render_javascript: true
      rendered_link_selector: "a[href*='/careers/jobs/']"
      apply_site_filters: true
```

Replace the placeholder URL and selector before running. Inspect `custom_career_pages_debug.json` for discovered roles and `custom_career_page_filters.json` for detected controls. A site redesign can invalidate selectors or change the meaning of a filter.
