# Account and Publishing Handoff

The website is ready. The remaining account steps must be completed by the account owner because they involve email verification, CAPTCHA, MFA, and private credentials.

## What Not To Share

Do not send passwords, email login credentials, GitHub recovery codes, or MFA codes to another person or an automation agent.

If help is needed after account creation, share one of these instead:

- A repository URL where this site should be pushed.
- A temporary GitHub collaborator invitation.
- A fine-scoped personal access token with only the permissions required for this repository, then revoke it after publishing.

## Recommended Names

Repository:

```text
acl-data-frontier-tutorial
```

Site title:

```text
The Data Frontier for Large Language Models
```

Expected Pages URL:

```text
https://<github-user>.github.io/acl-data-frontier-tutorial/
```

## Account Creation Checklist

1. Create an email account or use an existing email controlled by the tutorial owner.
2. Create a GitHub account at `https://github.com/signup`.
3. Verify the email address in GitHub.
4. Enable MFA on GitHub.
5. Create a public repository named `acl-data-frontier-tutorial`.

## Publishing Option A: Command Line

From this folder:

```bash
cd /Users/apeters/Documents/acl26_tutorial_deck/acl-data-frontier-pages
./scripts/publish_to_github.sh <github-user> acl-data-frontier-tutorial
```

Then enable Pages:

```text
Settings -> Pages -> Deploy from a branch -> main / root
```

## Publishing Option B: GitHub Web Upload

Use this if the command line is inconvenient:

1. Open the new repository in the browser.
2. Choose `Add file -> Upload files`.
3. Upload the contents of this folder, not the folder itself.
4. Commit to `main`.
5. Go to `Settings -> Pages`.
6. Select `Deploy from a branch`, branch `main`, folder `/ root`.

For web upload, upload the contents of `/Users/apeters/Documents/acl26_tutorial_deck/acl-data-frontier-pages`.

## Full PPTX

The PPTX is uploaded as a GitHub Release asset and linked from the website.

After the repository exists and `gh auth login` is complete:

```bash
cd /Users/apeters/Documents/acl26_tutorial_deck/acl-data-frontier-pages
./scripts/upload_pptx_release.sh
```

Local PPTX:

```text
/Users/apeters/Documents/acl26_tutorial_deck/claude-gen/ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx
```

## Verification After Publishing

Check:

- Homepage opens.
- Author portraits render.
- Download Slides points to the `ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx` release asset.
- Tutorial Recording appears and points to `acl26_data_tutorial_record_trimmed.mp4`.
- Representative Examples show selected pages from the current 122-slide deck.
- References and BibTeX render near the bottom.
