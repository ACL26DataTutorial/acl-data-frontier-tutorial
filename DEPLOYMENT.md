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
cd /Users/apeters/Downloads/acl-data-frontier-pages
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

The final deck is around 183 MB, above GitHub's normal 100 MB file limit. Upload it as a release asset:

```bash
cd /Users/apeters/Downloads/acl-data-frontier-pages
./scripts/upload_pptx_release.sh
```

Then add the release asset link to `index.html` if a direct download button is desired.

## 5. Verification

After deployment, verify:

- The homepage loads.
- The full slide gallery has 142 slides.
- Search works for terms such as `DataFlow`, `CaCo`, `agent`, and `MinerU`.
- `assets/speech.md` opens.
- `assets/outline.md` opens.
- The PPTX release asset downloads correctly, if uploaded.

