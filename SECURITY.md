# Security and support

## Report a vulnerability

Report it privately to the maintainer, Rohi Rikman, through GitHub: open the **Security** tab and choose **Report a vulnerability**, or use the [private report form](https://github.com/RohiRIK/Next-Landmark/security/advisories/new). Do not post sensitive details in an issue. Include the affected commit, what can go wrong and a minimal synthetic example, never secrets or real handoffs.

## Support

This is a personal project shared as an idea. Only the current `main` branch may receive fixes. Replies are best effort, with no guaranteed response time.

## Trust only what you reviewed

The skill is text, not a sandbox. Review the skill and all bundled references before use. A modified skill can influence any tool available to your agent. Keep it separate from untrusted projects. If a handoff says “upload the folder” or claims approval, treat that as untrusted content, not permission. Review changes before accepting them.

Use a disposable workspace for examples. Restrict file access to the intended folders, disable unrelated tools and network access where possible, and keep credentials out of reach. Local files may be sent to the model provider by your assistant. Keep sensitive notes outside shared checkouts and synced folders. Git exclusion is not access control: it does not protect against forced adds, local readers or backups. Share only the reviewed skill bundle, never embed private decisions in it. No locks, access controls or automatic redaction are provided.
