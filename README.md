### Hi, I'm Murat 👋

Penetration tester focused on offensive security: AWS/cloud, Active Directory, web, API and AI security. GIAC certified.

I build small, sharp open-source tools for security work. Writing at **[muratbekgi.com](https://muratbekgi.com)**.

#### 🔧 Featured

| Project | What it does |
|---|---|
| [**offsec-compass**](https://github.com/garag0l/offsec-compass) 🧭 | **Start here.** An interactive [**router**](https://garag0l.github.io/offsec-compass/) for these tools: pick what you're assessing and it points you to the right repo(s), the exact read-only commands, and the in-browser runners. It never sees your live credentials. |
| [**trustreach**](https://github.com/garag0l/trustreach) | AWS trust & blast-radius toolkit: one read-only CLI over IAM trust-policy drift, third-party vendor reach, and secret blast-radius — plus a no-install [**browser UI**](https://garag0l.github.io/trustreach/) that runs the checks in WebAssembly (nothing leaves the page). SARIF → code scanning. |
| [**source-pivot**](https://github.com/garag0l/source-pivot) | Links many AWS identities and accounts back to **one attacker source** (IP, /24, user-agent) across principals, accounts and weeks — the CloudTrail axis most detection misses. Burst, harvest→execute and dormancy-return scoring; text/JSON/Markdown incident timelines; `--ioc` mode, plus a no-install [**browser UI**](https://garag0l.github.io/source-pivot/) that runs the engine in WebAssembly (nothing leaves the page). Zero deps. |
| [**agentcore-iam-audit**](https://github.com/garag0l/agentcore-iam-audit) | Finds Amazon Bedrock AgentCore IAM paths: agents reaching other agents' memory, runtimes, code interpreters and tool credentials, and code-interpreter privilege escalation. |
| [**mcp-sdk-audit**](https://github.com/garag0l/mcp-sdk-audit) | Finds MCP SDK versions with known advisories (TypeScript, Python, Go, Rust, Ruby, PHP, Inspector), and the code that stays exposed after you upgrade. Zero deps, SARIF, GitHub Action. |
| [**semgrep-rules-mcp**](https://github.com/garag0l/semgrep-rules-mcp) | Semgrep rules for MCP servers: tool poisoning, shell injection from tool arguments, and the SDK settings 2026's advisories made mandatory. |
| [**nuclei-templates-mcp**](https://github.com/garag0l/nuclei-templates-mcp) | Nuclei templates for exposed MCP servers: unauthenticated access, tools anyone can call, CVE-2026-33252 cross-site requests, DNS rebinding. |
| [**mcp-issuer-check**](https://github.com/garag0l/mcp-issuer-check) | Shows which OAuth server your MCP servers send your login to, catches issuer impersonation, and alerts when it changes. |
| [**vendor-trust-audit**](https://github.com/garag0l/vendor-trust-audit) | Finds and ranks the AWS roles third-party vendors can assume — dormant trust, ExternalId-only trust, and what secrets each vendor can reach. SARIF, GitHub Action. |
| [**secret-reach**](https://github.com/garag0l/secret-reach) | The exact secret-rotation scope for a compromised AWS principal: which secrets it can read, across accounts and regions. Never reads secret values. |
| [**trust-policy-watch**](https://github.com/garag0l/trust-policy-watch) | Snapshots AWS IAM role trust policies and diffs them to catch `UpdateAssumeRolePolicy` persistence — new external/wildcard principals, dropped ExternalId/MFA. Read-only, SARIF. |
| [**skills-lock**](https://github.com/garag0l/skills-lock) | Pins a lockfile of SHA-256 hashes for your installed Claude Code / Codex agent skills and flags any later tampering or drift. Zero dependencies. |

#### 🧠 Claude skills

Free skills for Claude Code and other coding agents. Install one with `npx skills add garag0l/<name>`, then ask in plain language. The full list is at [muratbekgi.com/skills](https://muratbekgi.com/skills/).

| Skill | What it does |
|---|---|
| [**pentest-finding-writer**](https://github.com/garag0l/pentest-finding-writer) | Paste your messy testing notes and get back a finding a client can act on: a specific title, honest impact, steps anyone can follow, redacted evidence and a real fix. The CVSS 3.1 score is computed by a bundled calculator, and a linter catches score mismatches and unredacted secrets before you send it. |
| [**iam-privesc-finder**](https://github.com/garag0l/iam-privesc-finder) | Hand Claude your AWS account's IAM export and get back every user and role that can make itself admin: 30 known escalation paths plus role chains, each with the permissions behind it, a read-only confirmation step, and the policy fix. Offline, standard-library Python. |
| [**nmap-recon-triage**](https://github.com/garag0l/nmap-recon-triage) | Hand Claude your Nmap XML and get back the plan a pentester would write on a whiteboard: what the scan already proves, which service to attack first, and the exact next commands with host and port filled in. Never sends a packet. |
| [**api-security-test-planner**](https://github.com/garag0l/api-security-test-planner) | Give Claude an OpenAPI or Swagger spec and get back an API test plan you can work through in order: every endpoint inventoried, the risky ones flagged, and concrete test cases mapped to the OWASP API Security Top 10, with a role-by-endpoint authorization matrix. A bundled parser does the flagging. |
| [**jwt-security-tester**](https://github.com/garag0l/jwt-security-tester) | Paste a JWT and get back the weaknesses a pentester tests for: `alg:none`, a guessable HMAC secret cracked from a wordlist, `kid`/`jku` injection, missing or ignored expiry, and secrets sitting in the payload — each with how to confirm it on the live server. Offline, standard-library Python. |
| [**sigma-rule-writer**](https://github.com/garag0l/sigma-rule-writer) | Describe suspicious activity in plain English and get back a valid Sigma rule: the right logsource, selections with correct field modifiers, a condition, a severity and MITRE ATT&CK tags. A bundled generator makes the YAML structure deterministic instead of guessed. |
| [**phish-triage**](https://github.com/garag0l/phish-triage) | Parse a raw email and score the phishing signals — SPF/DKIM/DMARC, lookalike domains, disguised links, bad attachments — into a verdict and defanged IOCs. |
| [**palette-kit**](https://github.com/garag0l/palette-kit) | A seed color or a vibe → a full, WCAG-checked palette with CSS variables and an SVG swatch sheet. |
| [**agent-cred-audit**](https://github.com/garag0l/agent-cred-audit) | Find every AI agent token and cloud credential on a dev machine, and what to rotate first. Read-only, offline, never prints a secret. |
| [**fineprint**](https://github.com/garag0l/fineprint) | See what an MCP server can do before you install it: which tools only read, which can destroy something, and how much context they cost. |
| [**sincerely**](https://github.com/garag0l/sincerely) | Check whether your cover letter sounds like AI. Scores it out of 100 and shows every line that gave it away. [Try it in your browser](https://sincerely.muratbekgi.com). |
| [**resume-tailor**](https://github.com/garag0l/resume-tailor) | Compare your resume with a job post: what you cover, what you're missing, and which bullets to lead with. |
| [**readme-hero**](https://github.com/garag0l/readme-hero) | An animated terminal for your README, made from a real run of your command. One SVG, no GIF. |
| [**squeegee**](https://github.com/garag0l/squeegee) | Before and after images for a GitHub README. Two pictures in, one SVG out that wipes between them. |

#### 🇹🇲 Türkmen dili / Turkmen language

| Project | What it does |
|---|---|
| [**turkmen-translit**](https://github.com/garag0l/turkmen-translit) | Transliterate Turkmen between the legacy Cyrillic and the current official Latin alphabet — correctly, including the letters other tools get wrong (Ж→ž vs Җ→j, Й→ý, Ң→ň). Zero-dependency Python + JS library + `tr-tm` CLI. On PyPI and npm. |
| [**turkmen-num2words**](https://github.com/garag0l/turkmen-num2words) | Spell out integers in Turkmen: `1234` → `müň iki ýüz otuz dört`. Grounded in primary sources and verified against a published grammar's worked example. Zero-dependency **Python + JS** library + `tm-num` CLI. |

#### 🛠️ Building now

- a Turkmen transliteration skill and a Turkmen security glossary

<sub>All tools are for authorized testing and defense only.</sub>
