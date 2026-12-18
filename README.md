# Personal Website

Bilingual Persian/English personal portfolio hosted with GitHub Pages.

## Website
- Root entry: `index.html`
- Persian: `fa/`
- English: `en/`
- Shared styles: `css/`
- Images and icons: `images/`

## Project documentation
- [Master plan](docs/project-management/MASTER_PLAN.md)
- [Task queue](docs/project-management/TASKS.md)
- [Progress log](docs/project-management/PROGRESS.md)
- [Maintenance guide](docs/maintenance/SITE_MAINTENANCE.md)

## Validation
Run locally:

```bash
python scripts/validate_site.py
```

GitHub Actions runs the same static validation for pushes to `main` and pull requests targeting `main`.

## Contribution workflow
Read the master plan and task queue first. Work on one clearly scoped task, run validation, review the diff, and update the progress log. Prefer pull requests over direct changes to `main`.
