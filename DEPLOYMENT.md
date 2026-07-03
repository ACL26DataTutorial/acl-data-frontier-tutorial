# Deployment Checklist

This repository is ready to publish as a GitHub Pages site.

## 1. Create the GitHub Account

This step must be done by the account owner because GitHub requires email verification, CAPTCHA, and credential control.

Recommended repository name:

```text
acl-data-frontier-tutorial
```

Recommended public URL after deployment:

```text
https://<github-user>.github.io/acl-data-frontier-tutorial/
```

## 2. Push the Site

After logging in to GitHub locally, run:

```bash
cd /Users/apeters/Documents/acl26_tutorial_deck/acl-data-frontier-pages
./scripts/publish_to_github.sh <github-user> acl-data-frontier-tutorial
```

If `gh` is installed and authenticated, the script can create the repo. Otherwise, create the repository manually on GitHub first and then rerun the script.

## 3. Enable GitHub Pages

In the repository settings:

```text
Settings -> Pages -> Build and deployment -> Deploy from a branch -> main / root
```

GitHub usually publishes the site within 1-3 minutes.

## 4. Upload the Full PPTX

The current deck is uploaded as a release asset:

```bash
cd /Users/apeters/Documents/acl26_tutorial_deck/acl-data-frontier-pages
./scripts/upload_pptx_release.sh
```

The direct download button in `index.html` points to:

```text
https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx
```

## 5. Verification

After deployment, verify:

- The homepage loads.
- Author portraits render.
- The Tutorial Recording player appears and the release asset supports playback/range requests.
- Representative Examples show selected pages from the current 122-slide deck.
- References and BibTeX render near the bottom.
- The PPTX release asset downloads correctly.
