---
name: publish-html-plan
description: Publish an agent-created HTML plan or findings report to the user's hosted plan archive. Use whenever the user invokes $publish-html-plan, asks for an HTML plan, asks to put findings, results, or research in an HTML file, or asks to add an HTML report to hostedPlanes. Copy the finished HTML into ~/dev/hostedPlanes/plans, record its originating working folder and publication time in the main index, deploy the archive with Vercel production, and always return the new plan's direct public URL to the user.
---

# Publish HTML Plan

Archive a completed, self-contained HTML document and publish the updated plans index.

## Workflow

1. Finish the requested HTML document in the current working project.
2. Ensure the document is self-contained or that every referenced asset will remain reachable after copying only the HTML file.
3. Run the bundled publisher from the project directory:

   ```bash
   python3 <skill-directory>/scripts/publish_plan.py path/to/report.html --working-dir "$PWD"
   ```

   Resolve `<skill-directory>` to the directory containing this `SKILL.md`.

4. Let the script complete its production deployment. It copies the report, updates the embedded catalog in `~/dev/hostedPlanes/index.html`, and runs `vercel --prod --yes`.
5. Read the `Plan URL:` line printed after deployment.
6. End the user-facing response with a clickable link to that exact direct plan URL. Do not send only the archive homepage, Vercel inspector URL, or deployment root URL.

## Publishing rules

- Pass `--title "Custom title"` only when the HTML `<title>` is absent or unsuitable.
- Pass `--archive-root /custom/path` only when the user explicitly changes the archive location.
- Pass `--base-url https://custom.example` only when the archive's public base URL changes from `https://hosted-planes.vercel.app`.
- Pass `--no-deploy` only for validation or when the user explicitly requests a local-only archive update.
- Preserve the source file; the script copies it rather than moving it.
- Use the actual project working directory for `--working-dir`. Do not substitute the archive directory.
- Do not claim deployment success unless the Vercel command succeeds and prints a production URL.
- Treat returning the direct plan URL as a required completion step. Do not finish the task without it after a successful deployment.

## Recovery

If deployment fails, keep the copied report and catalog update in place, explain the Vercel error, and retry only after resolving authentication, connectivity, or project-linking issues. Do not send the direct URL as live until deployment succeeds.
