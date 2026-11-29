# Security and privacy

## Reporting a vulnerability or privacy exposure

If you suspect a security flaw, compromised credential, unintended disclosure or harmful handling of learner files, do not post sensitive details, secrets or original records in a public issue or pull request.

Use GitHub's private vulnerability reporting option for this repository if available. Otherwise, contact a maintainer privately through an existing contact channel; if no private channel is available, open a public issue asking for one without sensitive details. Supply a brief description, affected version, impact, and a non-sensitive reproduction description. Coordinate disclosure with the maintainer.

## Protect your own data

- Download personal learner reports, recordings, result files and study-state exports outside the repository. If you need local files in the checkout, use the ignored `local-private/` directory, and inspect staged changes before committing.
- Review any AI-generated improvement report before sharing. The development reporting workflow gives the report to the current user only; sharing remains voluntary. Do not include identifiable learner work or private conversation history in public issues.
- A local browser practice page is not a guarantee that data remains local when hosted elsewhere, opened through a third-party environment or shared with an AI service. Check the runtime's permissions and privacy settings, and share only the artifacts you intend to disclose.
- If a secret may have been committed, revoke or rotate it and notify the maintainer promptly; deleting a file in a new commit does not remove its historical copies.

## Supported releases

Report issues against the current release listed in [VERSION](VERSION). Older releases remain historical records with separately dated evidence. This project does not promise a fixed security-support or response-time SLA.
