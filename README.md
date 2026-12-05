# Applied Machine Learning in Empirical Finance

A PhD research project at the **[University of Twente](https://www.utwente.nl/)** in collaboration with **[Quoniam Asset Management](https://www.quoniam.com/)**.

[Visit the project website](https://digital-ai-finance.github.io/Applied-Machine-Learning-in-Empirical-Finance/)

## Research focus

The project investigates how machine learning and alternative data, including financial text, can improve the explanation and prediction of asset returns and inform portfolio construction under realistic market frictions.

## Team

| Name | Role | Institution |
|---|---|---|
| Joerg Osterrieder | Primary Supervisor | University of Twente |
| Axel Gross-Klussmann | Industry Supervisor | Quoniam Asset Management |
| Xiaohong Huang | Academic Co-Supervisor | University of Twente |
| Dennis Hoffmann | PhD Candidate | Quoniam Asset Management / University of Twente |

[Team profiles](https://digital-ai-finance.github.io/Applied-Machine-Learning-in-Empirical-Finance/team.html) · [Team publications](https://digital-ai-finance.github.io/Applied-Machine-Learning-in-Empirical-Finance/publications.html)

## About this repository

This repository hosts the project's public website, which presents the research project, team, working papers, and team publications.

### Publication updates

The team publications come from [OpenAlex](https://openalex.org/). The GitHub Actions workflow [Update publications](.github/workflows/update-publications.yml) refreshes `docs/data/publications.json` on the 1st of every month and publishes ordinary changes automatically. If a title disappears or more than 10 new titles arrive at once, the run stops without publishing. After checking the lists in the run log, start the workflow by hand with *accept_unusual_changes* ticked. To update locally, run `python fetch_openalex.py` in `docs/scripts/`.

## Research resources

See [Research resources](resources/README.md) for tools and datasets to facilitate research. The tools are maintained in standalone repositories to support discoverability, independent reuse and community contributions.
