# The Data Frontier for LLMs · ACL Tutorial Website

Static GitHub Pages site for the ACL tutorial deck:

**The Data Frontier for Large Language Models: Selection, Synthesis, and Tools**

## Contents

- `index.html`: GitHub Pages entry point.
- `style.css`: static frontend styling.
- `assets/authors/`: local circular author portraits.
- `assets/example_sources/`: selected slide PNG exports from the current deck.
- `assets/examples/`: compressed WebP previews used by the website.
- `build_site.py`: rebuilds the site from the local tutorial deck folder.

## Rebuild

The source deck is expected at:

```text
/Users/apeters/Documents/acl26_tutorial_deck/claude-gen/ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx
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

The current PPTX is uploaded to GitHub Releases and linked from the website.

Release asset:

```text
https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx
```

Local source PPTX:

```text
/Users/apeters/Documents/acl26_tutorial_deck/claude-gen/ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx
```

After the repository is pushed and `gh auth login` is complete, upload the PPTX as a release asset:

```bash
./scripts/upload_pptx_release.sh
```

## Tutorial Recording

The trimmed recording is uploaded to GitHub Releases and embedded on the website with an HTML video player.

Release asset:

```text
https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/acl26_data_tutorial_record_trimmed.mp4
```

Local source video:

```text
/Users/apeters/Documents/acl26_tutorial_deck/claude-gen/acl26_data_tutorial_record_trimmed.mp4
```

## Account Note

GitHub and email account creation require personal verification, credentials, and often CAPTCHA or email/SMS checks. The site is ready for publishing once the repository owner completes account creation and provides repository access or runs the commands above.
