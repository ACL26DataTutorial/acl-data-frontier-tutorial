# The Data Frontier for LLMs · ACL Tutorial Website

Static GitHub Pages site for the ACL tutorial deck:

**The Data Frontier for Large Language Models: Selection, Synthesis, and Tools**

## Contents

- `index.html`: GitHub Pages entry point.
- `style.css`, `script.js`: static frontend.
- `assets/slides/`: compressed WebP previews for all 142 slides.
- `assets/speech.md`: full read-aloud speaker script.
- `assets/outline.md`: detailed slide outline.
- `build_site.py`: rebuilds the site from the local tutorial deck folder.

## Rebuild

The source deck is expected at:

```text
/Users/apeters/Documents/acl26_tutorial_deck/codex_ppt_acl26_tutorial
```

Run:

```bash
python3 build_site.py
```

If Pillow is missing:

```bash
python3 -m pip install Pillow
```

## Publish to GitHub Pages

See `ACCOUNT_HANDOFF.md` for the account-creation handoff and web-upload path.

Create a GitHub repository, for example:

```text
acl-data-frontier-tutorial
```

Then push this folder manually:

```bash
git init
git add .
git commit -m "Create ACL tutorial GitHub Pages site"
git branch -M main
git remote add origin https://github.com/<YOUR_USER>/acl-data-frontier-tutorial.git
git push -u origin main
```

Or use the helper:

```bash
./scripts/publish_to_github.sh <YOUR_USER> acl-data-frontier-tutorial
```

In GitHub, open:

```text
Settings -> Pages -> Build and deployment -> Deploy from a branch -> main / root
```

The site will be available at:

```text
https://<YOUR_USER>.github.io/acl-data-frontier-tutorial/
```

## Full PPTX

The final PPTX is about 183 MB, which exceeds GitHub's normal 100 MB single-file limit. Recommended options:

- Upload the PPTX to a GitHub Release and link it from the site.
- Use Git LFS if the repository owner accepts that setup.
- Host the PPTX on institutional storage or cloud drive and replace the placeholder materials link.

Local source PPTX:

```text
/Users/apeters/Documents/acl26_tutorial_deck/codex_ppt_acl26_tutorial/codex_ppt_acl26_tutorial.pptx
```

After the repository is pushed and `gh auth login` is complete, upload the PPTX as a release asset:

```bash
./scripts/upload_pptx_release.sh
```

## Account Note

GitHub and email account creation require personal verification, credentials, and often CAPTCHA or email/SMS checks. The site is ready for publishing once the repository owner completes account creation and provides repository access or runs the commands above.
