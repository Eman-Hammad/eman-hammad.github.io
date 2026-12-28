# Eman Hammad: academic website

The text of this site lives in small data files in `_data`. The pages read those files, so you rarely need to touch layout code.

## Make a change

1. On GitHub, open the file from the table below.
2. Click the pencil (Edit this file), make the change, and click **Commit changes**.
3. Wait one to two minutes and refresh the site. The "Last updated" date changes by itself.
4. Open the **Actions** tab. A green check means the data files are fine. A red cross means something needs fixing: click it to see the file, the entry and what is wrong.

If a change breaks something, open the file, click **History**, open the last good version, copy its text back and commit.

## Which file to edit

| To change | Edit |
|---|---|
| Name, roles, short bio, full bio, photo, email, office, profile links | `_data/profile.yml` |
| News | `_data/news.yml` |
| Publications | `_data/publications.yml` |
| Career path | `_data/career.yml` |
| Highlights (the first four show on the home page) | `_data/highlights.yml` |
| Resources | `_data/resources.yml` |
| Teaching | `_data/teaching.yml` |
| Awards | `_data/awards.yml` |
| Professional service | `_data/service.yml` |
| Explore cards | `_data/explore.yml` |
| Top menu | `_data/navigation.yml` |
| Lab name, mission, logo, GitHub link, Join us text | `_data/istar/lab.yml` |
| Research areas | `_data/istar/areas.yml` |
| Projects, current and completed | `_data/istar/projects.yml` |
| Sponsor badges and logos | `_data/istar/sponsors.yml` |
| Team | `_data/istar/people.yml` |
| Team groups and their order | `_data/istar/groups.yml` |
| Site title, search description, search listing | `_config.yml` |

Each file starts with a short note on how to add an entry.

## Examples to copy

News, at the top of `_data/news.yml`:

```yaml
- date: "2027-01"
  text: One sentence of news.
  link: https://example.org
  link_label: Read more
```

Publication, at the top of `_data/publications.yml`:

```yaml
- title: "Paper title"
  authors: "First Author, Eman Hammad"
  venue: "Journal name, vol. 1 (2027)"
  year: 2027
  type: journal
  status: ""
  award: ""
  link: "https://doi.org/..."
```

Project, in `_data/istar/projects.yml`:

```yaml
- title: "Project title"
  sponsors: [NSF]
  years: 2027 to 2029
  role: Principal investigator
  link: ""
  status: current
```

Team member, in `_data/istar/people.yml`:

```yaml
- name: Full Name
  group: Ph.D. students
  topic: What they work on
  photo: ""
  link: ""
```

## Three rules for data files

- Keep the spaces at the start of each line as they are.
- Put "double quotes" around text that contains a colon.
- Write `""` when a link or photo is empty.

## Add a photo

1. Open `assets/img` (for team photos, `istar/assets`), then **Add file > Upload files**.
2. Use a square JPG of about 800 by 800 pixels, with a simple name such as `eman.jpg`.
3. Put its path in the data file, for example `photo: /assets/img/eman.jpg`.

## Placeholders

Text that starts with `TODO` is unfinished and is underlined on the site. The check in the **Actions** tab lists all of them.

## Go public

In `_config.yml`, change `under_construction: true` to `false`. Until then the site can be opened by anyone with the address, but it asks search engines not to list it.

## Larger changes

- **Colors and fonts:** the first lines of `assets/css/site.css`.
- **A new university:** `_data/profile.yml`, `_data/career.yml`, and the tagline and description in `_config.yml`.
- **Your own domain:** Settings > Pages > Custom domain, then change `url` in `_config.yml`.
- **Moving iSTAR to its own site:** copy this whole repository. In the copy, delete `index.md` and every file in `pages` except `research.html` and `contact.html`. In `istar/index.html`, change the `permalink` line to `/`. Then shorten `_data/navigation.yml`. The lab's text is already separate, in `_data/istar`. In this repository, point the iSTAR Team menu item to the new address.

## How it is organized

```
_config.yml      site settings
_data/           all the text; _data/istar is the lab
index.md         home page
pages/           About, Research and projects, Publications, Teaching, News, Resources and highlights, Contact and join us
istar/           team page, lab logo and lab styles
_layouts/        page frames
_includes/       reusable parts; _includes/graphics has the drawings
assets/          styles, script and images
tools/           the data check that runs in Actions
```

GitHub builds the site with Jekyll. There is nothing to install or upgrade.
