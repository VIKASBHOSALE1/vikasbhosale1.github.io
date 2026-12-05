# Vikas Bhosale - Portfolio

Personal portfolio of **Vikas Bhosale**, Data Analyst and Data Engineer (SQL, Excel, Power BI, Tableau, Azure Databricks, Azure Data Factory).
Plain HTML, CSS and JavaScript. There is no build step.

## Structure
```
index.html                 page content (edit text here)
css/style.css              theme and layout
js/main.js                 dashboard viewer
assets/img/                portrait and project images
assets/Vikas_Bhosale_Resume.pdf   file behind the Download Resume button
assets/source/             original photo
tools/                     scripts that regenerate images and the resume (optional)
CHANGELOG.md               what changed in each version
```

## Run locally
```
python -m http.server 8000
```
Open http://localhost:8000

## Deploy (GitHub Pages)
1. Create a repository named `VIKASBHOSALE1.github.io` and push this project to the `main` branch.
2. In the repository go to **Settings -> Pages**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. The site goes live at https://vikasbhosale1.github.io after a minute.

## Update workflow
```
git pull
# edit files
git add -A
git commit -m "feat: add new project"      # or fix: / docs: / style:
git push
```
Cut a release when you finish a set of changes:
```
# update CHANGELOG.md first, then
git tag -a v1.1.0 -m "Add new project"
git push origin --tags
```

## Roll back
See what changed: `git log --oneline` and `git tag`.

- Undo one bad change safely (keeps history): `git revert <commit-id>` then `git push`
- Restore the whole site to a release: `git checkout v1.0.0 -- .` then `git commit -m "revert to v1.0.0"` and `git push`
- Preview an old version without changing anything: `git checkout v1.0.0`, then return with `git checkout main`

Avoid `git reset --hard` followed by `git push --force` on `main`, because it permanently deletes history.
