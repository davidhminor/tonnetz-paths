# Security

The current main branch is supported. Please contact the repository owner privately about vulnerabilities. Use GitHub private reporting if available. Include the affected revision, browser, steps and impact. Omit credentials, personal data and private music. Avoid public reports until a fix is available.

## Owner checklist after initial push

Review Settings → Code security. Enable Dependabot alerts, secret scanning, push protection and code scanning where supported. Check private vulnerability reporting if eligible. Dependabot version updates are separate from alerts.

Under Settings → Rules, protect main against deletion and force pushes. Require pull requests and the smoke check after its first successful run if available. Require a second reviewer when there is another maintainer. Review access before adding collaborators and before changing visibility.
