# 营销策划报告

## 市场与竞品调研

# CrewAI Market Research Report: Customer, Audience & Competitive Landscape
**Prepared by: Lead Market Analyst | Project: Enterprise Marketing Automation Campaign for CrewAI (crewai.com)**

*Research methodology note: Five focused web research queries were executed (search limit reached). All key findings below carry source dates and URLs. Sources published before 2026 are labeled **[Historical Background]**. Claims that could not be verified within the search budget are explicitly flagged as **[UNVERIFIED]**.*

---

## 1. Executive Summary

CrewAI has evolved from an open-source multi-agent Python framework into a self-described **"Enterprise Agent Build & Runtime"** — a platform where business teams and engineers build agents together while platform teams govern them centrally (source: crewai.com homepage, accessed 2026-11-25, https://crewai.com/). The company claims usage by **65% of the Fortune 500** and **~2 billion cumulative agentic executions** (~450M/month) — both vendor-reported figures without independent audit.

The 2026 enterprise buying environment is defined by three forces that should shape this campaign:
1. **Committee-based purchasing**: Business leaders now co-lead AI investment decisions alongside CIOs/CTOs; buying groups have grown to ~10.9 people with ~11.3-month evaluation cycles (6sense, 2026-11-02).
2. **Trust over hype**: Buyers demand security/governance proof, transparent pricing, and verifiable ROI — not demos. CrewAI's own survey shows security & governance (34%) and integration ease (30%) dominate platform selection criteria.
3. **A trust headwind**: Four CVEs disclosed in 2026 (CERT/CC VU#221883) plus community complaints about observability paywalls and opaque execution-based pricing create objections the campaign must proactively neutralize.

Two direct competitors — **LangChain/LangGraph (+LangSmith)** and **Microsoft Agent Framework (+Foundry/Agent 365)** — attack from opposite flanks: engineering control/transparency vs. full-stack enterprise ecosystem lock-in. CrewAI's winning lane is **speed-to-production for role-based multi-agent workflows with centralized governance**, proven by flagship case studies (PwC, AB InBev, DocuSign).

---

## 2. The Customer: CrewAI: Company Profile & Market Positioning

### 2.1 Company Snapshot

| Fact | Date | Source |
|---|---|---|
| Founded Jan 2024; CEO João (Joe) Moura (ex-Director of AI Engineering, Clearbit); COO Rob Bailey. Framework open-sourced Nov 2023. **150 enterprise customers within 6 months** of founding | Nov 2025 **[Historical Background]** | https://www.insightpartners.com/ideas/crewai-scaleup-ai-story/ |
| $18M total funding (Insight Partners-led Series A), CrewAI Enterprise launched | Oct 22, 2024 **[Historical Background]** | https://www.insightpartners.com/ideas/crewai-launches-multi-agentic-platform-to-deliver-on-the-promise-of-generative-ai-for-enterprise/ |
| OSS 1.0 GA: 1.4B+ cumulative executions, 60% of Fortune 500 running Crews & Flows, 40k GitHub stars, 5.2k forks; enterprise partners IBM, PwC, NVIDIA; ecosystem partners Arize, Databricks, Galileo, HPE | Oct 2025 **[Historical Background]** | https://blog.crewai.com/crewai-oss-1-0-we-are-going-ga/ |
| Current claim: "Used by 65% of the Fortune 500"; positioning "The Enterprise Agent Build & Runtime" with Discover / Build / Govern / Optimize pillars; no-code visual editor exportable to Python; Control Plane with real-time tracing, RBAC, audit logs, HITL approval gates, PII-masking runtime hooks | Accessed 2026-11-25 | https://crewai.com/ |
| ~2 billion agentic executions in trailing 12 months; named production customers: **PepsiCo, Johnson & Johnson, PwC, US Department of Defense, DocuSign, AB InBev, BDO, NTT Data, Experian** | Jan 2026 (page undated; date corroborated by multiple secondary sources) | https://crewai.com/blog/lessons-from-2-billion-agentic-workflows |
| Selected for Enterprise Tech 30 (AI Infrastructure / Agent Development) second consecutive year | ~Jan 2026 (page undated) | https://blog.crewai.com/crewai-selected-for-the-enterprise-tech-30/ |
| Reported Series B: $20M on 2026-04-15, ~$177M post-money valuation, $38.5M total raised | Apr 2026 — **[UNVERIFIED]**: only database search snippets (PitchBook/ForgeGlobal); no official press release found; other databases conflict ($18M–$24.5M). Do not cite in campaign materials without confirmation | https://pitchbook.com/profiles/company/590845-78 |

### 2.2 Product & Commercial Structure (verified 2026-11-25)

- **CrewAI AMP (Agent Management Platform)**: two deployment paths — AMP Cloud (managed SaaS) and AMP Factory (self-hosted on customer VPC/Kubernetes). Compliance claims: SOC 2 Type II, HIPAA; enterprise tier adds SAML/OIDC SSO + JIT provisioning, RBAC; enterprise materials list FedRAMP High (vendor-stated; request audit reports before citing). Sources: https://www.speakeasy.com/blog/ai-agent-framework-comparison (Nov 2026); https://crewai.com/pricing (accessed 2026-11-25).
- **Public pricing today**: Free tier (visual editor + AI copilot, GitHub integration, **50 workflow executions/month**) + custom-priced Enterprise. The former $99 Basic tier was removed from the website and moved to an **AWS Marketplace contract ($99/mo, 100 executions/mo, 2 live crews, 5 seats)**. Enterprise includes 45-day onboarding, dedicated Slack/Teams support, "flexible overage" with no public unit price. Sources: https://crewai.com/pricing (2026-11-25); https://www.lindy.ai/blog/crew-ai-pricing (Sep 2026).
- **Known pricing friction**: CrewAI docs do not clearly define how one "workflow execution" is counted for multi-step crews; third-party articles conflict on tier structure (Activepieces' $25 Professional tier is unconfirmed single-source; aramb's $99/$500/$1,000 ladder matches the retired lineup). **This ambiguity is itself a marketing liability given buyers' #1 demand is transparent pricing (see §4).**

### 2.3 Market Positioning Statement (as observed)

CrewAI positions itself as the **cloud-neutral, Python-first, AI-native middle path**: faster to build than LangGraph, less locked-in than Microsoft's stack, with an enterprise governance layer (AMP) that pure OSS frameworks lack. Its official comparison page frames Microsoft Agent Framework as suited only to organizations "already standardized on Microsoft cloud, Entra ID, and .NET runtimes" (https://crewai.com/compare/crewai-microsoft-agent-framework-automation-anywhere, accessed 2026).

---

## 3. Customer Pain Points

### 3.1 Enterprise-Side Pain Points (what CrewAI's buyers struggle with)

**Primary source: CrewAI "2026 State of Agentic AI Survey" — published 2026-02-11** (https://crewai.com/blog/the-state-of-agentic-ai-in-2026). Sample: 500 C-level/executives at companies with $100M+ revenue and 5,000+ employees across 7 global regions. *Caveat: vendor-published, unaudited.*

- Adoption: 65% already using AI agents; 81% fully adopted or scaling across teams; **100% plan to expand adoption in 2026**; 74% call production deployment a critical priority; expected average scale-up of 33% in 2026.
- **Top scaling barriers**: data readiness & integration challenges **35%**; talent/skills gap **33%**; technology limitations **27%**; budget constraints **25%**; only 23% lack clear use cases.
- **Platform evaluation criteria**: security & governance **34%** > ease of integration with existing systems/data **30%** > reliability/performance **24%**; time-to-value and ROI ranked last (2%) — a striking inversion vs. typical vendor messaging.
- 57% prefer building on existing open-source tools rather than from scratch.

**Corroborating enterprise pains from CrewAI's production blog (Jan 2026**, https://crewai.com/blog/lessons-from-2-billion-agentic-workflows):
- Quality/trust (hallucinations, output consistency) is the **#1 blocker to production**.
- The **demo-to-production gap**: prototyping tools outnumber production tools ~10:1; most teams stall between impressive demo and reliable system.
- Frequent breaking changes across framework versions; over-layered abstractions ("graph architectures screenshot well but are a debugging nightmare in production").

**Adoption-gap pain (Apr 2026**, https://blog.crewai.com/enterprise-ai-saas-adoption-multi-agent-crews/): enterprises buy AI platforms, endure painful onboarding, stall after 1–2 use cases; customers use only ~10% of purchased functionality; adoption cycles stretch from weeks to 6 months, jeopardizing renewal-time value realization.

**Independent corroboration (IDC, 2026)**: buyers' biggest AI-vendor complaints are limited integration with existing systems, model/data opacity, and lock-in fears (34% each), plus overpromising and unclear pricing (31% each); 69% of organizations see a significant gap between AI spend and measurable financial outcomes (https://www.idc.com/resource-center/blog/the-enterprise-ai-deal-has-changed-heres-what-vendors-need-to-prove/, Sep–Oct 2026).

### 3.2 CrewAI-Specific Pain Points (objections the campaign must answer)

| Pain point | Evidence & date | Source |
|---|---|---|
| **Security trust shock**: 4 CVEs — CVE-2026-2275 (Code Interpreter sandbox fallback → RCE), CVE-2026-2285 (arbitrary local file read via JSON loader), CVE-2026-2286 (SSRF in RAG search tool), CVE-2026-2287 (runtime Docker-liveness fallback → RCE); chainable via prompt injection. As of CERT's last update, vendor had addressed only 2 of 4; no complete patch confirmed | CERT/CC VU#221883: disclosed 2026-03-26, first published 2026-03-30, updated 2026-05-20 | https://www.kb.cert.org/vuls/id/221883 |
| ⚠️ Conflicting remediation status: Atlan claims all four fixed and Code Interpreter removed entirely — contradicts CERT page as of May 2026. **[UNVERIFIED — resolve against current CERT/CrewAI GitHub status before any security messaging]** | 2026-09-18 | https://atlan.com/know/ai-agent/what-is-crewai/ |
| **Observability black box**: final prompts sent to LLMs not visible, no tool-call tracing in OSS; production-grade observability gated behind paid AMP; noisy default logs; hierarchical mode fans out costly model calls | Cybernews review (titled 2026, exact date unconfirmed); Reddit thread ~mid-2025 **[Historical Background]** | https://cybernews.com/ai-tools/crewai-review/ ; https://www.reddit.com/r/AI_Agents/comments/1l6rw2n/whos_using_crewai_really/ |
| **Opaque, escalating costs**: per-execution billing scales fast; prices hidden behind signup; hard execution caps with no overage on free tier | Cybernews 2026 review; Lindy Sep 2026 | Same as above; https://www.lindy.ai/blog/crew-ai-pricing |
| **Reliability defects**: hierarchical delegation bug (GitHub issue #4783, reported Mar 2026) closed "not planned" without maintainer response; non-deterministic agent "drift" in production requiring Flows constraints | Atlan 2026-09-18 (note: Atlan is a data-governance vendor with competitive bias); Towards AI 2026 production guide (team forced fallback from hierarchical to sequential after 40 production runs) | https://atlan.com/know/ai-agent/what-is-crewai/ ; https://pub.towardsai.net/langgraph-vs-crewai-vs-autogen-which-ai-agent-framework-should-your-enterprise-use-in-2026-3a9ebb407b09 |
| **OSS security gaps**: no built-in auth, audit logs, or access control in the open-source framework; memory/knowledge features tied to local storage; cross-Crew memory silos with no managed federation or metric-definition governance | Cybernews 2026; Atlan 2026-09-18; Reddit ~2025 **[Historical Background]** | As above |

**Strategic implication**: The campaign's "ease of use, scalability, integration" pillars map directly onto the top enterprise barriers (integration 35%, talent 33%) — but must be paired with a **trust-and-transparency track** (security posture, pricing clarity, observability) or it will collide with documented objections.

---

## 4. The Customer's Customers: Target Audience Demographics, Preferences & Engagement

### 4.1 Who Buys (Demographics & Buying Committee)

- **Committee decision-making with split rights**: CIO/CTO lead AI funding decisions (63%), but business-function C-levels (62%) and CFOs (61%) are statistically neck-and-neck; 42% of CEOs plan to hire a Chief AI Officer within 12 months. *(IDC C-Suite Tech Survey, Sep 2026; webinar 2026-10-07 — https://www.idc.com/resource-center/blog/the-enterprise-ai-deal-has-changed-heres-what-vendors-need-to-prove/)*
- Among 266 CIO/CTO/CAIO/CISO/CDO respondents (Fortune 50–Global 2000 skew), **business leaders' decision influence now equals IT's**; **84% treat security/compliance as non-negotiable**. *(Mayfield "The Agentic Enterprise in 2026," month unspecified — https://www.mayfield.com/the-agentic-enterprise-in-2026/)*
- Typical buying committee spans **11 roles**: economic buyer, end-user champion, IT/architecture, infosec, privacy/DPO, legal, procurement, finance, AI governance board, CAIO/CDO, model-risk (regulated industries). Security/privacy hold the strongest veto over data terms. *(Rework qualitative framework, undated — https://resources.rework.com/libraries/ai-startup-growth/ai-buying-committee)*
- For first-time capability purchases, buying groups grew from 8.4 to **10.9 people**; evaluation cycles from 8.2 to **11.3 months**. *(6sense 2026 Buyer Experience Report, published 2026-11-02, n=4,611 — https://6sense.com/blog/9-findings-2026-b2b-buyer-experience-report)*
- **Generational shift**: Millennials + Gen Z now **71% of B2B buyers** (vs. 64% in 2022); under-40 decision-makers pull in 6.8 stakeholders on average vs. 3.5 for older execs; 57% of younger buyers consult peers pre-purchase. *(Sopro State of Prospecting research; 2025 edition data with 2026 edition based on 442 senior decision-makers — https://sopro.io/resources/blog/b2b-buyer-statistics-and-insights/)* — the 2025 baseline figures are **[Historical Background]**.
- Company-size definitions vary by research house (G2: mid-market 250–999, enterprise 1,000–4,999, large enterprise 5,000+). CrewAI's own survey targets the 5,000+ / $100M+ revenue segment — consistent with this project's "medium to large enterprise" target. *(G2 2026 AI Agents Insight Report methodology, July 2026 survey — https://sell.g2.com/g2-2026-ai-agents-insight-report)*

**Persona synthesis for the campaign:**
1. **Economic buyer** — Business-line C-level/COO/VP Ops (co-equal with CIO): cares about workflow outcomes, margin impact, renewal-time value. Reach with AB InBev-style outcome stories.
2. **Technical champion** — Head of AI/ML platform, principal engineer: cares about debuggability, deterministic control, Python fit. Reach with architecture deep-dives, OSS credibility, Docs/GitHub.
3. **Gatekeepers** — CISO/CIO/procurement/CFO: care about SOC 2/HIPAA evidence, VPC deployment, cost predictability. Reach with ungated security & pricing collateral.

### 4.2 What They Prefer (Evaluation & Content Preferences)

- **Market momentum**: ~8 in 10 B2B buyers' companies purchased AI agent software/services in the past 12 months (+25% YoY); 54% expect agents to manage >25% of org workflows by 2028. Crossing into the mainstream requires proving: improvement to familiar workflows, operation within existing systems/policies, and ROI that survives compute/oversight/rework costs. *(G2 2026 AI Agents Insight Report, survey July 2026, n=1,019 — https://sell.g2.com/g2-2026-ai-agents-insight-report)*
- **Transparent pricing is the #1 vendor demand for the 4th consecutive year**; 83% of buyers shortlist ≤3 products; AI products were 59% of purchases; 75% of AI-tool buyers say expectations were met. *(TrustRadius 2026 B2B Buying Disconnect, survey Jan 2026, published 2026-07-15 — https://www.prnewswire.com/news-releases/trustradius-2026-b2b-buying-disconnect-report-reveals-ai-has-changed-how-buyers-research-but-not-what-they-trust-302825792.html)*
- **70% of CXOs want self-service trials in their own environment before committing**. *(Mayfield 2026, n=266 — link above)*
- Capability over price in model selection; Anthropic + OpenAI capture 86% of enterprise LLM API spend; agent traffic is 80% of OpenRouter tokens. *(Menlo Ventures 2026 State of Enterprise AI, survey 2026-09-08–26, ~400 US enterprise decision-makers covering >$4B AI spend — https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)*
- Usage-based pricing preference: only 9% of buyers find per-seat pricing fair; 57% want usage-based; 74% re-compare at renewal — **[UNVERIFIED: secondary SaaStr LinkedIn summary of G2 2026 report; original not opened]** (https://www.linkedin.com/posts/saastr_g2s-2026-ai-agents-report-only-9-of-buyers-activity-7516868504583712768-7Uqz).

### 4.3 Where They Engage (Channels & Audience Engagement)

- **AI chatbots are the new discovery layer**: 82% of buyers got software recommendations from AI chatbots in the past 24 months; 51% start software research with AI rather than Google. But **review sites (38%) just overtook AI chatbots (37%) as the #1 shortlist influence**; "evaluation" is now the longest journey stage. *(G2 AI Search Insight Report, survey June 2026, n=1,038 + 55 interviews, published 2026-07-22 — https://www.prnewswire.com/news-releases/ai-is-making-software-easier-to-find-and-harder-to-buy-according-to-new-g2-research-302831346.html)*
- **Trust hierarchy**: 63% use AI for purchase research but **94% fact-check it**; 74% rely on user reviews; analyst reports used by only 13% (down 63% since 2022); most influential resources remain **product demos, free trials, prior experience, user reviews**. *(TrustRadius 2026, published 2026-07-15 — link above)*
- **Day-1 shortlist determinism**: 92% of eventual winners were on the buyer's Day-1 shortlist; 71% of buying groups have ≥2 preferred vendors on Day 1; 81% use LLMs but only 26% use them to discover new vendors (LLMs mostly validate mid-funnel). Implication: content for finance/IT/procurement must be **ungated and shareable**. *(6sense, 2026-11-02 — link above)*
- **Developer influence channel**: 48.2% of developers evaluate/recommend/shortlist tools at work; 59.5% influence via feedback/requirements; only 17.7% make final purchase decisions and 9.3% hold budget — roughly **2.7 evaluators per decision-maker**. *(Stack Overflow 2026 Developer Survey, fielded 2026-06-23–08-05, n=30,903 across 169 countries, published 2026-10-06 — https://survey.stackoverflow.co/2026/work)*
- Developer information behavior: 82.7% search online, **69.9% ask AI agents**, 43.7% go straight to maintained repos; only 8% post in public forums; community participation is declining due to AI (64.1% visit Stack Overflow less for simple questions), yet 15.9% visit more to verify AI answers; trust in AI is conditional (48% trust only when easily verifiable). *(Stack Overflow 2026 Community — https://survey.stackoverflow.co/2026/community)*
- Community remains the highest-ROI developer-marketing channel per 64% of developer-marketing teams (Draft.dev 2026 survey); 90% of professional developers use AI coding agents weekly, 68% daily (JetBrains 2026, n=15,000+, fielded May–July 2026) — **[UNVERIFIED individually: sourced via DevMarkLab compilation with transparent citations, originals not opened]** (https://devmarklab.com/blog/developer-marketing-statistics-2026/).

**CrewAI's own engagement assets [partially UNVERIFIED — fifth search blocked]:** GitHub OSS presence (40k stars/5.2k forks as of Oct 2025 GA post **[Historical Background]**), the annual **CrewAI Signal conference** (Signal 2025 referenced as venue for DocuSign and AB InBev executive talks — https://crewai.com/events; https://crewai.com/blog/how-to-build-agentic-systems-the-missing-architecture-for-production-ai-agents), an active engineering blog, and a case-study library (https://crewai.com/case-studies). Current 2026 Discord/community size, social follower counts, and campaign channel performance **could not be verified within the search limit**.

---

## 5. Competitor Analysis (Two Direct Competitors)

### 5.1 Competitor 1: LangChain / LangGraph + LangSmith

**Positioning**: MIT-licensed **low-level orchestration framework** for stateful, cyclic/branching multi-agent systems, paired with LangSmith for enterprise observability/evaluation. Managed deployment renamed from LangGraph Platform to **LangSmith Deployment** at LangGraph 1.0 (Oct 2025 **[Historical Background]**). *(Official framework guide 2026-06-06 — https://www.langchain.com/resources/ai-agent-frameworks; ZenML updated Nov 2025 **[Historical Background]** — https://www.zenml.io/blog/langgraph-pricing)*

**Pricing (official page accessed 2026-11-25 — https://www.langchain.com/pricing):**
- Developer: $0, 1 seat, 5k base traces/mo.
- Plus: **$39/seat/mo**, unlimited seats, 10k traces/mo, 1 free small serverless deployment.
- Enterprise: custom; **only tier with self-hosted/hybrid deployment**, custom SSO/ABAC/RBAC, SLAs.
- **July 2026 repricing**: abandoned per-node billing ($0.001/node → briefly $0.005/agent run per PricingSaaS snapshots 2025-10-05 vs. 2026-01-01) in favor of **resource-time LSU billing at $1.00/LSU**, metered per second (e.g., runtime compute 0.0675 LSU/vCPU-hr). Serverless scales to zero. *(Speakeasy Nov 2026 — https://www.speakeasy.com/blog/ai-agent-framework-comparison; PricingSaaS diff — https://pricingsaas.com/companies/langchain/diffs/2025Q4)*. Note: several 2026 third-party articles (e.g., Activepieces, checked 2026-10-30) still cite obsolete per-node pricing — always verify against the live page.

**Strengths vs. CrewAI (third-party production evidence, 2026):**
- **Production reliability lead**: deterministic graph execution + native state persistence; one healthcare deployment ran ~18,000 intakes over 6 months with zero "unexpected path" incidents; native first-class human-in-the-loop interrupt/resume (CrewAI requires custom wrappers); more predictable token costs via explicit node structure. *(Towards AI 2026 enterprise framework guide — https://pub.towardsai.net/langgraph-vs-crewai-vs-autogen-which-ai-agent-framework-should-your-enterprise-use-in-2026-3a9ebb407b09)*
- Full-lifecycle observability/evals via LangSmith; fully public pricing.

**Weaknesses vs. CrewAI:**
- Steeper learning curve; novice teams need ~10–14 engineer-days to reach production vs. a 3-day demonstrable CrewAI demo (same Towards AI source). Even LangChain's own guide concedes CrewAI wins for **fast role-based multi-agent prototyping** (2026-06-06, link above).
- Billing complexity: predicting a LangSmith bill requires forecasting seats + trace volume + deployment resources simultaneously (Speakeasy, Nov 2026).

**Competitive takeaway**: LangGraph attacks CrewAI's weakest flank — debuggability and deterministic control (echoing the Reddit/Cybernews complaints). CrewAI's counter must showcase **Flows' deterministic orchestration** (as in the DocuSign architecture) rather than leaning solely on autonomous crews.

### 5.2 Competitor 2: Microsoft Agent Framework (MAF) + Azure AI Foundry + Agent 365

**Critical 2026 landscape shift**: AutoGen and Semantic Kernel have been **merged into Microsoft Agent Framework**, built by the original teams. **MAF 1.0 GA: April 2, 2026** (official wording; some third parties say April 3 — defer to Microsoft). The **AutoGen repo was archived 2026-11-20** with no further bug/security fixes. Any "CrewAI vs. AutoGen" framing is now outdated. *(Build 2026 announcement, May 2026 — https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-at-build-2026-announce/; https://learn.microsoft.com/en-us/agent-framework/overview/; https://github.com/microsoft/autogen)*

**The full-stack play:**
- **MAF (MIT open-source SDK)**: combines AutoGen's multi-agent simplicity with SK's enterprise features (state management, type safety, middleware, telemetry) plus graph workflows and long-running/HITL state; Go version in public preview.
- **Foundry Hosted Agents** (Build 2026, May 2026): containerized hosting, scale-to-zero, per-session VM-isolated sandboxes, Entra identity, zero-config OpenTelemetry→App Insights; CodeAct in Hyperlight micro-VM sandboxes (alpha).
- **Agent 365 GA 2026-05-01**: cross-cloud agent control plane (explicitly covering AWS Bedrock and Google Cloud agents), **$15/user/mo** or bundled in M365 E7. *(https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/)*
- **Distribution power**: Foundry used by **80,000+ customers including 80% of the Fortune 500** (Ignite 2025, 2025-11-18 **[Historical Background]**; note this is platform-level, not MAF-specific — Microsoft publishes no standalone MAF adoption stats). *(https://techcommunity.microsoft.com/blog/appsonazureblog/building-ai-apps-and-agents-for-the-new-frontier/4470165)*

**Strengths vs. CrewAI**: unmatched enterprise distribution; native Entra/Purview/Defender governance; migration funnels from the entire AutoGen + Semantic Kernel installed base; Agent 365's cross-cloud coverage neutralizes simple "vendor lock-in" attacks.

**Weaknesses vs. CrewAI**: best fit for Microsoft-standardized (.NET/Azure/Entra) shops — CrewAI's own comparison page frames it exactly this way (https://crewai.com/compare/crewai-microsoft-agent-framework-automation-anywhere); heavier stack; MAF is young (GA April 2026) with unproven independent production track record; per-user Agent 365 pricing conflicts with buyers' usage-based preference **[preference stat UNVERIFIED, see §4.2]**.

**Comparative positioning matrix:**

| Dimension | CrewAI | LangGraph/LangSmith | Microsoft MAF stack |
|---|---|---|---|
| Core promise | Business+eng unified agent platform, fast role-based builds, central governance | Engineering control, deterministic stateful orchestration, full observability | End-to-end enterprise stack inside existing Microsoft governance |
| Sweet spot | Python teams needing speed-to-production + no-code access | Python teams needing maximum control/reliability | .NET/Azure-standardized enterprises |
| Public pricing | Free 50 exec/mo + custom Enterprise (opaque overage) | Fully public: $39/seat + $1/LSU resource metering | MAF free; Agent 365 $15/user/mo; Foundry consumption |
| Self-hosting | AMP Factory (K8s/VPC) | LangSmith Enterprise tier only | Foundry/Azure-centric; Agent 365 governs cross-cloud |
| Key vulnerability | 2026 CVEs, observability paywall, execution-count ambiguity | Learning curve, slower time-to-demo, 3-variable billing | Ecosystem gravity perceived as lock-in; young framework |

*(All cells sourced in §2, §5.1, §5.2; snapshot as of Nov 2026.)*

---

## 6. Customer Case Studies (Two Flagship Stories for the Campaign)

> **Evidence caveat applying to both**: all quantitative outcomes are **CrewAI-published (vendor-reported)**; no independent audit or customer-side press-release confirmation was found. Secure customer sign-off and, ideally, joint-webinar verification before amplifying numbers in paid media.

### Case Study 1: PwC — Enterprise-Scale GenAI Adoption & the Global "Agent OS"

- **Use case**: proprietary-language code generation and long-specification document processing; PwC selected CrewAI as a foundational layer of its **agent operating system** — characterized by CrewAI as "not a pilot, a full enterprise deployment."
- **Results**: code-generation accuracy for a proprietary language rose **from ~10% to 70%+** (CrewAI blog also frames this as "700%+ accuracy improvement"); major reduction in long-document turnaround; PwC uses CrewAI's monitoring stack (task duration, tool selection, human-vs-agent effort) to **prove ROI internally** — though no dollar ROI figure is published.
- **Dates & sources**: case page undated — https://crewai.com/case-studies/pwc-accelerates-enterprise-scale-genai-adoption-with-crewai; integration blog undated, promotion LinkedIn post ~late July 2025 **[Historical Background]** — https://crewai.com/blog/pwc-choses-crewai-to-help-power-theirglobal-agent-os; PwC's own agent-OS launch press release **2025-03-27 [Historical Background]** (does **not** mention CrewAI) — https://www.pwc.com/us/en/about-us/newsroom/press-releases/pwc-launches-ai-agent-operating-system-enterprises.html.
- **Campaign angle**: the ideal **CIO/CAIO governance story** — a Big-4 firm betting its agent OS on CrewAI, with measurement-driven ROI discipline that mirrors IDC's "prove financial outcomes" mandate. Also a channel asset: PwC is simultaneously a customer and enterprise partner (Oct 2025 GA post).

### Case Study 2: AB InBev — Autonomous Customer Operations at Global Scale

- **Use case**: dozens of production use cases on CrewAI AMP; flagship is a contact-center transformation handling **20 million tickets/year**, previously 100% human — now **30% fully autonomous and 70% human-in-the-loop**.
- **Results**: AI influences **~$30 billion of decisions annually**; "multi-million-dollar" profit impact (no precise figure published). Source attribution: AB InBev Chief Technology & Strategy Officer **David Almeida**, speaking at CrewAI Signal.
- **Dates & sources**: Jan 2026 — https://crewai.com/blog/lessons-from-2-billion-agentic-workflows; follow-up article 2026 (post-January, page undated) — https://crewai.com/blog/a-missing-layer-in-agentic-systems.
- **Campaign angle**: the **economic-buyer/COO story** — autonomy with HITL safety rails at Fortune-500 scale, directly answering the "quality/trust is the #1 production blocker" pain and the 34% security-first evaluation criterion. The 30/70 autonomy split is a credible, non-hyperbolic headline.

**Supporting story (bonus, weaker quantification): DocuSign** — earliest CrewAI Flows adopter; 5-agent architecture (Identifier/Researcher/Composer/Validator/Orchestrator) inside deterministic Flow control; Salesforce + Snowflake integration; three-layer validation (LLM-as-judge, source-grounded hallucination checks, API quality scoring); rigorous same-period A/B test of agent vs. human sales outreach showed research time cut **from hours to minutes** and open/reply/conversion rates matching or exceeding human reps (no percentages published). Sources: Jan 2026 blog (above) and undated architecture post referencing Signal 2025 — https://crewai.com/blog/how-to-build-agentic-systems-the-missing-architecture-for-production-ai-agents. Excellent **technical-champion** content demonstrating integration + determinism.

**⚠️ Do NOT use**: PepsiCo appears only in customer name-drops with **no dedicated CrewAI case page or quantified outcome**; the widely circulated PepsiCo×PwC and PepsiCo×Salesforce Agentforce cases belong to **other technology stacks** and must not be attributed to CrewAI (https://www.pwc.com/us/en/library/case-studies/pepsico-ai-sustainability-case-study.html; https://www.salesforce.com/consumer-goods/resources/pepsico-transforms-operations-with-agentic-ai/). Likewise, the "$1B savings + $1B revenue over 5 years" figure in the Jan 2026 blog is an **anonymous customer's goal, not an achieved result**.

---

## 7. Strategic Recommendations for the Campaign

Grounded strictly in the verified findings above:

1. **Lead with governance + integration, not speed alone.** CrewAI's own survey (2026-02-11) ranks security/governance (34%) and integration ease (30%) far above time-to-value (2%). Anchor the "ease of use, scalability, integration" brief in Control Plane capabilities (RBAC, audit, HITL gates, PII masking) and named integrations (Salesforce/Snowflake per DocuSign).
2. **Run a trust-repair track in parallel.** Before launch, resolve the CVE remediation status against CERT/CC and CrewAI GitHub (**currently contradictory — flagged UNVERIFIED**), then publish an ungated security posture page (SOC 2 Type II evidence, AMP Factory VPC architecture, patch timeline). 84% of CXOs treat security as non-negotiable (Mayfield 2026).
3. **Fix pricing transparency as a marketing act.** Transparent pricing is buyers' #1 demand for four straight years (TrustRadius, 2026-07-15), while CrewAI's execution counting is undefined publicly and overage pricing is hidden. Publish an execution-count definition and a workload cost calculator; this simultaneously counters LangSmith's fully public pricing advantage.
4. **Win the Day-1 shortlist via reviews + AI-answer surfaces.** 92% of winners are on the Day-1 shortlist (6sense, 2026-11-02); review sites (38%) edge out AI chatbots (37%) for shortlist influence (G2, 2026-07-22). Prioritize G2/review-site presence and structured, factual comparison content that LLMs can cite accurately (51% of buyers start research in AI).
5. **Two-track content for the committee.** Economic buyers: AB InBev 30%-autonomy/$30B-decision narrative and PwC ROI-measurement story. Technical champions: DocuSign Flows architecture deep-dive, honest hierarchical-vs-sequential guidance, and OSS-to-AMP upgrade path — distributed via GitHub/docs/community, where 48.2% of developers evaluate tools and 43.7% go straight to maintained repos (Stack Overflow 2026). Keep finance/IT/procurement collateral **ungated and shareable** (6sense).
6. **Offer self-service evaluation.** 70% of CXOs want trials in their own environment (Mayfield 2026); demos/free trials remain the most influential resources (TrustRadius 2026). Promote the free 50-execution tier plus a guided enterprise sandbox with observability visible — directly rebutting the "observability paywall" objection.
7. **Reframe competitive battlecards for the 2026 reality.** Retire all "vs. AutoGen" material (repo archived 2026-11-20). Against LangGraph: concede control, win on time-to-production (3-day demo vs. 10–14 engineer-days) and business-user accessibility. Against Microsoft: target hybrid/multi-cloud and Python-first shops, but avoid naive lock-in attacks given Agent 365's cross-cloud coverage.

---

## 8. Unverified Claims Register (Search Limit Reached — 5/5 Used)

| Claim | Status | Recommended resolution |
|---|---|---|
| CrewAI Series B $20M / ~$177M valuation (Apr 2026) | Conflicting databases; no primary press release found | Obtain official announcement before any financial messaging |
| Full remediation of all four 2026 CVEs / Code Interpreter removal | Atlan (2026-09-18) contradicts CERT/CC (updated 2026-05-20) | Check current CERT VU#221883 + CrewAI GitHub releases |
| G2 usage-based pricing preferences (9%/57%/74%) | Secondary SaaStr LinkedIn summary only | Verify in G2 2026 AI Agents Insight Report original |
| JetBrains/Draft.dev/GitHub developer-engagement stats | Via DevMarkLab compilation; originals not opened | Cite compilation cautiously or verify originals |
| CrewAI 2026 community metrics (Discord size, current GitHub stars, Signal 2026 details, social/channel performance) | Fifth search blocked by tool limit | Request first-party analytics from CrewAI |
| "65% of Fortune 500" and "2B executions" | Vendor self-reported, unaudited; "usage" includes free OSS users — not comparable to Microsoft's 80% paid-platform figure | Use with attribution ("CrewAI reports…") |
| Exact publication dates of several CrewAI blog posts (pages undated) | Dates inferred from secondary corroboration (Jan 2026, Apr 2026) | Confirm with CrewAI content team |
| FedRAMP High listing in enterprise materials | Vendor-stated | Request audit documentation |

---

*Report compiled from five research passes completed against live sources; snapshot current as of the latest accessed pages (2026-11-25). Historical sources (2024–2025) are labeled throughout and used only for baseline context.*

## 项目与目标受众分析

# CrewAI Enterprise Marketing Automation Campaign
## Project Understanding & Target Audience Profile

**Prepared by: Chief Marketing Strategist**
**Basis: CrewAI Market Research Report (Lead Market Analyst, snapshot 2026-11-25) + strategic synthesis**
**Status: Complete working document for campaign development — includes verified findings, strategic interpretation, and explicit verification gates**

---

# PART I — PROJECT UNDERSTANDING

## 1. The Assignment in Plain Terms

CrewAI — a multi-agent AI platform that has evolved from an open-source Python framework into a self-described **"Enterprise Agent Build & Runtime"** — has engaged us to build a comprehensive marketing campaign that **boosts awareness and adoption among enterprise clients**. The brief specifies three product pillars to emphasize (**ease of use, scalability, integration capabilities**), one audience (**tech-savvy decision-makers in medium-to-large enterprises**), and one proof mechanism (**success stories demonstrating transformative potential**).

My core strategic read after reviewing the research: **the brief as written is directionally right but sequenced wrong.** The market evidence says the three requested pillars are *table stakes*, not differentiators. What actually decides enterprise deals in 2026 is **trust** — security/governance proof, pricing transparency, and verifiable outcomes. The campaign must therefore deliver the brief's three pillars **wrapped inside a trust-and-proof architecture**, or it will spend budget amplifying claims into a documented wall of objections.

This is not a deviation from the brief; it is the condition for the brief to work.

## 2. What We Are Actually Selling (Product Truth)

| Layer | What it is | Campaign implication |
|---|---|---|
| **CrewAI OSS** | Python-first, role-based multi-agent framework (Crews) + deterministic orchestration (Flows); 40k GitHub stars / 5.2k forks as of Oct 2025 GA **[Historical]** | The credibility engine and top-of-funnel. Developers evaluate here (48.2% evaluate/recommend tools; 43.7% go straight to maintained repos — Stack Overflow 2026). Cannot be marketed with hype; must be marketed with working code. |
| **CrewAI AMP (Agent Management Platform)** | Commercial governance/runtime layer: no-code visual editor exportable to Python, Control Plane with real-time tracing, RBAC, audit logs, HITL approval gates, PII-masking runtime hooks | The monetization story and the answer to the #1 evaluation criterion (security & governance, 34%). This is where "enterprise" lives. |
| **AMP Cloud vs. AMP Factory** | Managed SaaS vs. self-hosted on customer VPC/Kubernetes | The gatekeeper unlock. Factory is the answer to data-residency, sovereignty, and CISO veto power. Must be a headline capability, not a footnote. |
| **Compliance posture** | SOC 2 Type II, HIPAA claimed; SAML/OIDC SSO + JIT provisioning at enterprise tier; FedRAMP High vendor-stated | Usable **only with attribution and documentation in hand**. FedRAMP High requires audit evidence before any public claim. |
| **Commercial structure** | Free tier (visual editor + copilot, GitHub integration, 50 executions/mo) + custom-priced Enterprise (45-day onboarding, dedicated Slack/Teams support, undefined "flexible overage"); former $99 Basic moved to AWS Marketplace ($99/mo, 100 exec, 2 crews, 5 seats) | **A structural liability.** Execution counting is publicly undefined; overage unit price hidden. Transparent pricing is buyers' #1 vendor demand four years running (TrustRadius, 2026-07-15). Fixing this is a marketing act, not just a pricing act. |

**Scale claims available to us:** "Used by 65% of the Fortune 500"; ~2 billion cumulative agentic executions (~450M/month trailing 12 months); named production customers include PepsiCo, Johnson & Johnson, PwC, US DoD, DocuSign, AB InBev, BDO, NTT Data, Experian; Enterprise Tech 30 selection two consecutive years; enterprise partners IBM, PwC, NVIDIA; ecosystem partners Arize, Databricks, Galileo, HPE.

**Mandatory framing rule:** all scale figures are **vendor-reported and unaudited**, and "usage" includes free OSS users — it is *not* comparable to Microsoft's paid-platform figures. Every use must carry attribution ("CrewAI reports…"). No unqualified superlatives.

## 3. The Market Reality We Are Launching Into

Three forces define the 2026 buying environment and constrain every creative decision:

**Force 1 — The committee replaced the champion.**
Buying groups have grown from 8.4 to **10.9 people**; evaluation cycles from 8.2 to **11.3 months** (6sense, 2026-11-02, n=4,611). Decision rights are split: CIO/CTO lead AI funding (63%) but business-function C-levels (62%) and CFOs (61%) are statistically neck-and-neck (IDC C-Suite Survey, Sep 2026). Business leaders' influence now *equals* IT's (Mayfield 2026, n=266). Typical committees span ~11 roles including infosec, privacy/DPO, legal, procurement, finance, AI governance board, and model-risk in regulated industries — with **security/privacy holding the strongest veto**.

> **Strategic consequence:** A single-hero-message campaign cannot win. We need a **multi-persona content system** where each committee member can independently find, verify, and internally forward their own proof. And because evaluation runs ~11 months, we need **nurture depth**, not a launch spike.

**Force 2 — Trust outranks speed, decisively.**
CrewAI's own survey of 500 executives at $100M+/5,000+ employee firms (2026-02-11) ranks platform selection criteria: **security & governance 34% > integration ease 30% > reliability/performance 24% > … time-to-value and ROI last at 2%.** Top scaling barriers: data readiness/integration **35%**, talent/skills gap **33%**, technology limitations 27%, budget 25%; only 23% lack clear use cases. Independently, IDC (Sep–Oct 2026) finds top vendor complaints are limited integration, model/data opacity, and lock-in fears (34% each), overpromising and unclear pricing (31% each), and **69% of organizations see a significant gap between AI spend and measurable financial outcomes**. 84% of CXOs treat security/compliance as non-negotiable (Mayfield).

> **Strategic consequence:** The "wow demo" era is over. Note the striking inversion — buyers rank *time-to-value last*. Leading with "build agents in minutes" speaks to the criterion buyers care least about. Lead with **governed integration into systems they already run**, then let speed be the pleasant surprise.

**Force 3 — There is a live trust headwind against this specific brand.**
Four CVEs disclosed 2026 (CERT/CC VU#221883: CVE-2026-2275 sandbox-fallback RCE, -2285 arbitrary local file read, -2286 SSRF in RAG search, -2287 Docker-liveness fallback RCE; chainable via prompt injection). As of CERT's last update (2026-05-20), only 2 of 4 addressed. Atlan (2026-09-18) claims all four fixed and Code Interpreter removed — **directly contradicting CERT; status UNVERIFIED**. Alongside this: community complaints about observability gated behind paid AMP, invisible final prompts / no tool-call tracing in OSS, opaque escalating per-execution costs, a hierarchical-delegation bug (GitHub #4783, Mar 2026) closed "not planned," and non-deterministic agent drift requiring Flows constraints.

> **Strategic consequence:** This is the single largest risk to campaign ROI. Amplifying awareness while these objections sit unanswered converts spend into competitive ammunition — LangGraph's entire pitch attacks exactly this flank. **A trust-repair workstream is a launch prerequisite, not a phase-two nice-to-have.**

## 4. The Central Strategic Problem: The Demo-to-Production Gap

The most valuable insight in the research is this: **prototyping tools outnumber production tools roughly 10:1**, and most enterprise teams stall between an impressive demo and a reliable system (CrewAI production blog, Jan 2026). Compounding it, enterprises buy AI platforms, endure painful onboarding, stall after 1–2 use cases, and use only **~10% of purchased functionality**, with adoption cycles stretching from weeks to six months — jeopardizing renewal-time value realization (CrewAI, Apr 2026). Quality/trust (hallucinations, output consistency) is the **#1 blocker to production**.

Meanwhile 65% of surveyed enterprises already use agents, 81% are fully adopted or scaling, **100% plan to expand in 2026**, 74% call production deployment a critical priority, and expected scale-up averages 33%. G2 (July 2026, n=1,019) finds ~8 in 10 B2B buyers' companies purchased agent software/services in the past 12 months (+25% YoY), and 54% expect agents to manage >25% of org workflows by 2028.

**Synthesis: the market is not short on AI ambition or AI pilots. It is short on AI that survives production.** Awareness of "another agent platform" is worthless. Awareness of *"the platform that gets agents through production, governed"* is scarce and valuable.

### Proposed Campaign Thesis

> **"From demo to production — governed."**
> CrewAI is the enterprise agent build-and-runtime where business teams and engineers build together, and platform teams govern centrally — so agents ship to production and stay there.

**Pillar re-sequencing (brief honored, order corrected):**

| Brief pillar | Reframed campaign expression | Evidence anchor |
|---|---|---|
| Ease of use | **"Business and engineering build together"** — no-code visual editor that exports to real Python; closes the 33% talent-gap barrier without creating shadow IT | Visual editor → Python export; 57% prefer building on existing OSS |
| Integration | **"Agents that live inside your systems"** — governed connectors to Salesforce, Snowflake and the existing stack; answers the #1 scaling barrier (35%) and #1 IDC complaint (34%) | DocuSign Salesforce + Snowflake architecture |
| Scalability | **"Proven at Fortune-500 volume, with the brakes on"** — ~450M executions/month; 20M tickets/year at 30% full autonomy + 70% HITL | AB InBev; PwC Agent OS |
| *(Added)* **Trust** | **"Nothing runs that you can't see, trace, approve, or audit"** — Control Plane, RBAC, audit logs, HITL gates, PII masking, VPC deployment | AMP; SOC 2 Type II / HIPAA (with docs) |

## 5. Competitive Frame — Where We Win

Two direct competitors attack from opposite flanks. **Critical currency note: AutoGen and Semantic Kernel merged into Microsoft Agent Framework (MAF 1.0 GA 2026-04-02); the AutoGen repo was archived 2026-11-20. All "vs. AutoGen" material must be retired immediately.**

| Dimension | **CrewAI** | LangChain/LangGraph + LangSmith | Microsoft MAF + Foundry + Agent 365 |
|---|---|---|---|
| Core promise | Business+eng unified build, fast role-based agents, central governance | Engineering control, deterministic stateful orchestration, full observability | End-to-end stack inside existing Microsoft governance |
| Sweet spot | Python teams needing speed-to-production + business-user access | Python teams needing maximum control | .NET/Azure/Entra-standardized shops |
| Public pricing | Free 50 exec/mo + custom Enterprise (opaque overage) | Fully public: $39/seat/mo + $1.00/LSU resource metering (July 2026 repricing) | MAF free; Agent 365 $15/user/mo (GA 2026-05-01) or M365 E7 bundle; Foundry consumption |
| Self-hosting | AMP Factory (K8s/VPC) | Enterprise tier only | Azure-centric; Agent 365 governs cross-cloud incl. AWS Bedrock & Google Cloud |
| Distribution | 65% F500 (vendor-reported, incl. OSS) | Deep OSS/engineering mindshare | Foundry: 80,000+ customers, 80% F500 **[Historical, Ignite 2025]** — platform-level, not MAF-specific |
| Key vulnerability | 2026 CVEs, observability paywall, execution-count ambiguity | Learning curve (~10–14 engineer-days to production vs. CrewAI 3-day demo); 3-variable billing forecast | Ecosystem gravity; MAF young (GA Apr 2026), thin independent production record; per-user pricing |

**Our winning lane:** *cloud-neutral, Python-first, AI-native middle path* — faster to production than LangGraph, less ecosystem-bound than Microsoft, with a governance layer pure OSS lacks.

**Battlecard discipline:**
- **vs. LangGraph:** concede control graciously; win on time-to-production and business-user accessibility. **Must showcase Flows' deterministic orchestration** (DocuSign pattern), never autonomous crews alone — otherwise we walk into their strength. Even LangChain's own guide (2026-06-06) concedes CrewAI wins fast role-based prototyping.
- **vs. Microsoft:** target hybrid/multi-cloud and Python-first shops. **Do not run naive lock-in attacks** — Agent 365 explicitly covers AWS Bedrock and Google Cloud agents, which neutralizes that line. Attack weight-of-stack and framework youth instead, factually.

## 6. Proof Assets — Approved, Conditional, and Prohibited

**Tier 1 — Flagship, usable with customer sign-off:**

- **AB InBev (Economic-buyer story).** Dozens of production use cases on AMP; contact center handling **20M tickets/year**, previously 100% human → now **30% fully autonomous, 70% human-in-the-loop**; AI influences **~$30B of decisions annually**; "multi-million-dollar" profit impact (no precise figure). Attributed to CTO & Strategy Officer **David Almeida** at CrewAI Signal. Sources: Jan 2026 production blog; follow-up 2026 post. *Why it wins:* the 30/70 split is credible and non-hyperbolic — it answers the quality/trust blocker and the 34% security-first criterion in a single number.
- **PwC (CIO/CAIO governance story).** CrewAI as foundational layer of PwC's global **agent operating system** — "not a pilot, a full enterprise deployment." Proprietary-language code-generation accuracy **~10% → 70%+**; major long-document turnaround reduction; PwC uses CrewAI monitoring (task duration, tool selection, human-vs-agent effort) to prove ROI internally. *Caveats:* case page undated; PwC's own agent-OS press release (2025-03-27) does **not** mention CrewAI; no dollar ROI published. PwC is simultaneously customer and enterprise partner — a channel asset as well as a story.
- **DocuSign (Technical-champion story).** Earliest Flows adopter; 5-agent architecture (Identifier / Researcher / Composer / Validator / Orchestrator) inside deterministic Flow control; Salesforce + Snowflake integration; three-layer validation (LLM-as-judge, source-grounded hallucination checks, API quality scoring); same-period A/B test vs. human sales outreach showed research time **hours → minutes** with open/reply/conversion matching or exceeding human reps (no percentages published). *Why it wins:* it is the integration + determinism proof, and the direct rebuttal to LangGraph's reliability attack.

**Tier 2 — Name-drops only, no quantified claims:** PepsiCo, J&J, US DoD, BDO, NTT Data, Experian.

**🚫 PROHIBITED IN ALL CAMPAIGN MATERIALS:**
1. **PepsiCo outcome claims.** No dedicated CrewAI case page exists. The circulating PepsiCo×PwC and PepsiCo×Salesforce Agentforce cases belong to **other stacks** and must never be attributed to CrewAI.
2. **"$1B savings + $1B revenue over 5 years."** This is an *anonymous customer's goal*, not an achieved result.
3. **Series B / valuation figures** ($20M, ~$177M post-money, Apr 2026) — conflicting databases, no primary release. UNVERIFIED.
4. **Any claim that all four CVEs are remediated** until resolved against current CERT VU#221883 + CrewAI GitHub releases.
5. **FedRAMP High** without audit documentation in hand.
6. **"700%+ accuracy improvement"** as a standalone headline — mathematically defensible from 10%→70% but reads as hype to a trust-skeptical audience. Use the absolute figures.

**Universal caveat:** every quantitative outcome above is **CrewAI-published, unaudited, with no customer-side press confirmation found**. Secure written customer sign-off and ideally joint-webinar verification before paid amplification.

## 7. Scope of Work — Deliverables

**Workstream A — Trust & Transparency Foundation (launch prerequisite)**
1. Resolve CVE remediation status against CERT/CC + GitHub; publish an **ungated security posture page**: patch timeline, SOC 2 Type II evidence path, AMP Factory VPC reference architecture, data-flow/PII-masking documentation.
2. Publish a **public definition of "one workflow execution"** for multi-step crews + a **workload cost calculator** with worked examples at 3 scales. Neutralizes both the pricing objection and LangSmith's public-pricing advantage.
3. **Observability-in-trial**: make tracing visible during evaluation to directly rebut the paywall complaint.
4. Honest engineering guidance: hierarchical vs. sequential trade-offs, drift containment via Flows, OSS security boundaries and the OSS→AMP upgrade path.

**Workstream B — Persona Content System (see Part II §6)**
Three parallel tracks — Economic Buyer, Technical Champion, Gatekeeper — plus a shared, ungated, forwardable proof library.

**Workstream C — Day-1 Shortlist & AI-Answer Surface Optimization**
Review-site presence (G2 and peers), structured factual comparison pages LLMs can cite accurately, refreshed competitive battlecards (AutoGen retired), consistent entity/fact hygiene across docs, blog, and third-party profiles.

**Workstream D — Self-Service Evaluation Path**
Free 50-execution tier promoted as a genuine trial + **guided enterprise sandbox** with observability visible and a documented route to AMP Factory for in-VPC evaluation (70% of CXOs want trials in their own environment — Mayfield).

**Workstream E — Flagship Story Amplification**
AB InBev / PwC / DocuSign as three format families: executive narrative, architecture deep-dive, and joint webinar/live verification.

**Workstream F — Long-Cycle Nurture**
~11.3-month evaluation reality requires staged nurture mapped to committee roles, plus post-sale adoption content addressing the ~10%-functionality-utilization problem (renewal protection = expansion revenue).

## 8. Success Metrics (proposed for client alignment)

| Horizon | Metric | Rationale |
|---|---|---|
| Leading | Day-1 shortlist inclusion rate (win/loss interviews) | 92% of eventual winners were on the Day-1 shortlist (6sense) |
| Leading | Review-site volume/quality; AI-answer citation accuracy | Reviews 38% vs. chatbots 37% shortlist influence (G2) |
| Leading | Ungated security/pricing page engagement from IT/finance/procurement domains | Committee forwarding behavior |
| Mid | Sandbox/trial starts → first governed production workflow | The demo-to-production gap is our thesis; measure it |
| Mid | Multi-threaded accounts (≥3 committee roles engaged) | 10.9-person committees |
| Lagging | Enterprise pipeline, cycle length vs. 11.3-month benchmark | Realistic cycle expectation |
| Lagging | Post-sale use-case count per account (vs. 1–2 stall pattern) | Renewal-time value realization |

## 9. Risks, Dependencies & Verification Gates

| # | Risk / dependency | Gate before launch |
|---|---|---|
| 1 | CVE status contradiction (CERT vs. Atlan) | **Hard gate.** Resolve against primary sources; no security messaging until resolved |
| 2 | Pricing opacity | **Hard gate.** Execution definition + calculator published |
| 3 | Case-study numbers unaudited | Written customer sign-off; joint verification preferred |
| 4 | FedRAMP High / compliance claims | Audit documentation obtained |
| 5 | Series B / valuation | Official announcement or omit entirely |
| 6 | Vendor-reported scale claims | Attribution language enforced in every asset |
| 7 | G2 usage-based pricing prefs (9%/57%/74%) | UNVERIFIED secondary summary — verify original before citing |
| 8 | JetBrains / Draft.dev developer stats | UNVERIFIED compilation — verify originals or cite cautiously |
| 9 | CrewAI 2026 community metrics (Discord, current stars, Signal 2026, channel performance) | Request first-party analytics — search budget exhausted |
| 10 | Undated blog posts | Confirm dates with CrewAI content team |
| 11 | Competitor pricing volatility (LangChain repriced July 2026; many third-party articles still cite obsolete per-node pricing) | Re-verify live pricing pages at each battlecard refresh |

---

# PART II — TARGET AUDIENCE PROFILE

## 1. Audience Definition & Firmographics

**Primary segment:** Medium-to-large enterprises. Note that definitions vary by research house — G2 (2026) uses mid-market 250–999, enterprise 1,000–4,999, large enterprise 5,000+. CrewAI's own survey targets **5,000+ employees / $100M+ revenue**, which aligns with this project's "medium to large enterprise" mandate.

**Recommended targeting tiers:**

| Tier | Firmographics | Posture |
|---|---|---|
| **Tier 1 — Primary** | 5,000+ employees, $100M+ revenue; existing AI budget; Python present somewhere in the stack; hybrid/multi-cloud | Full committee campaign; ABM |
| **Tier 2 — Secondary** | 1,000–4,999 employees; scaling AI beyond 1–2 pilots; strong engineering function | Technical-champion-led, bottom-up OSS→AMP |
| **Tier 3 — Opportunistic** | 250–999 with sophisticated AI teams; Microsoft-*non*-standardized | Self-serve + community-led |

**Technographic sweet spot (highest win probability):**
- Python-first or Python-significant engineering culture
- **Hybrid / multi-cloud** (not exclusively Azure/Entra/.NET) — this is the explicit seam against Microsoft
- Already running OSS AI tooling (57% prefer building on existing open-source tools)
- Existing Salesforce / Snowflake / Databricks footprint (integration proof lands hardest)
- Has stalled between pilot and production — the demo-to-production gap is our best qualifier

**Disqualifiers / low-priority:** deeply Microsoft-standardized .NET/Entra shops with Agent 365 already deployed; organizations seeking maximum low-level graph control with no business-user involvement (LangGraph's home turf); pure price-shoppers with no governance requirement.

**Vertical priorities (inferred from proven references):** professional services/consulting (PwC), CPG & beverage manufacturing (AB InBev), SaaS/e-signature/legal-tech (DocuSign), plus adjacent regulated verticals where AMP Factory + HITL resonate — financial services/data (Experian, BDO), healthcare/pharma (J&J, HIPAA claim), public sector/defense (US DoD — **contingent on FedRAMP evidence**), IT services (NTT Data).

## 2. The Buying Committee — Not a Single Buyer

**This is the defining structural fact of the audience.** ~10.9 people, ~11.3-month evaluation, ~11 roles, split decision rights, security veto. Under-40 decision-makers pull in **6.8 stakeholders on average vs. 3.5** for older execs, and 57% of younger buyers consult peers pre-purchase (Sopro). Millennials + Gen Z are now **71% of B2B buyers**, up from 64% in 2022 **[2025 baseline, Historical]**.

**Implication:** our audience is *tech-savvy by default*, digitally self-directed, peer-validated, and allergic to gated hype. And every asset must survive being forwarded into a Slack channel or Teams thread by someone who is not the recipient we wrote it for.

### Role map

| Role | Decision power | Primary concern |
|---|---|---|
| Business-line C-level / COO / VP Ops | Co-equal economic buyer (62%) | Workflow outcomes, margin, renewal-time value |
| CIO / CTO | Leads AI funding (63%) | Architecture fit, governance, portfolio rationalization |
| CFO | Near-equal influence (61%) | Cost predictability, ROI that survives compute/oversight/rework |
| Head of AI/ML Platform, Principal Engineer | Evaluates/recommends; rarely holds budget | Debuggability, determinism, Python fit, drift |
| CISO / Infosec | **Strongest veto** | CVEs, sandbox isolation, PII, audit trail |
| Privacy / DPO | Strong veto over data terms | Data residency, PII masking, retention |
| Legal / Procurement | Contractual gate | Terms, liability, pricing clarity, exit/portability |
| AI Governance Board / CAIO / CDO | Emerging gate (42% of CEOs plan a CAIO hire within 12 months) | Policy, model risk, oversight design |
| Model-risk (regulated industries) | Compliance gate | Validation, explainability, evidence |
| End-user champion (ops/marketing/service leads) | Adoption driver | Usability, workflow fit, no-code access |
| Finance analyst / FinOps | Cost modeling | Execution counting, overage exposure |

## 3. Three Priority Personas (full profiles)

---

### PERSONA A — "The Outcome Owner" (Economic Buyer)
**Titles:** COO, VP Operations, Chief Digital Officer, business-line C-level, SVP Customer Operations, CAIO
**Firmographics:** 5,000+ employees, $100M+ revenue; owns a P&L or a large operational function
**Demographic skew:** 38–55; increasingly millennial; MBA/operations or engineering background; time-poor, outcome-literate, AI-curious but not AI-technical

**Job to be done:** *"Convert AI spend into measurable operational outcomes at scale — without a public failure."*

**Pains:**
- 69% of organizations see a gap between AI spend and measurable financial outcomes (IDC)
- Teams stall after 1–2 use cases; only ~10% of purchased functionality used; adoption stretches to 6 months, threatening renewal justification
- Quality/trust — hallucinations, inconsistent output — is the #1 production blocker
- Overpromising vendors (31% complaint, IDC) have burned credibility internally

**What they need to believe:** that autonomy can be deployed *with brakes on*, at real volume, and measured.

**Winning message:** **"30% fully autonomous. 70% human-in-the-loop. 20 million tickets a year."** AB InBev's split is the single most persuasive artifact we own for this persona — it is ambitious *and* modest, which reads as truth. Pair with PwC's measurement discipline (task duration, tool selection, human-vs-agent effort) to show ROI is provable, not asserted.

**Objections → responses:**
| Objection | Response |
|---|---|
| "We've been burned by AI promises" | Named Fortune-500 production deployments, not pilots; published monitoring methodology |
| "What if an agent says something wrong to a customer?" | HITL approval gates, three-layer validation (DocuSign), PII masking |
| "How do I prove ROI to my CFO?" | PwC's internal ROI measurement stack; cost calculator; ungated finance collateral |
| "Will my org actually adopt it?" | No-code editor for business teams + 45-day onboarding; adoption content addressing the 10% trap |

**Channels:** LinkedIn, executive peer networks, industry conferences (CrewAI Signal), practitioner webinars with named customer executives, review sites, AI-chatbot answers they will fact-check.
**Content formats:** 2-page outcome briefs, customer-narrated video, joint webinar with AB InBev/PwC leadership, ROI methodology one-pager, ungated PDF built for forwarding.
**KPI:** multi-threaded engagement (≥3 roles), executive webinar attendance, opportunity creation.

---

### PERSONA B — "The Builder" (Technical Champion)
**Titles:** Head of AI/ML Platform, Director of AI Engineering, Principal/Staff Engineer, ML Architect, Senior Data Engineer
**Firmographics:** any tier; concentrated in Python-first, hybrid-cloud engineering orgs
**Demographic skew:** 28–45; heavily millennial/Gen Z; GitHub-active, docs-native, AI-assisted daily

**Job to be done:** *"Get multi-agent workflows into production and keep them debuggable, deterministic, and affordable — without owning a 3am incident."*

**Pains (documented, specific, and non-negotiable to address honestly):**
- Demo-to-production gap; prototyping tools outnumber production tools ~10:1
- Final prompts not visible; no tool-call tracing in OSS; production observability gated behind paid AMP; noisy default logs
- Hierarchical mode fans out costly model calls; delegation bug #4783 closed "not planned"
- Non-deterministic agent drift; one team forced fallback from hierarchical to sequential after 40 production runs
- Frequent breaking changes across versions; over-layered abstractions — *"graph architectures screenshot well but are a debugging nightmare in production"*
- OSS has no built-in auth, audit logs, or access control; memory tied to local storage; cross-Crew memory silos
- Talent/skills gap is the #2 scaling barrier (33%)

**Behavioral data:** 48.2% evaluate/recommend/shortlist tools; 59.5% influence via feedback/requirements; only 17.7% make final decisions and 9.3% hold budget — **~2.7 evaluators per decision-maker** (Stack Overflow 2026, n=30,903, 169 countries). Information behavior: 82.7% search online, **69.9% ask AI agents**, 43.7% go straight to maintained repos, only 8% post in public forums. Trust in AI is conditional — 48% trust only when easily verifiable; 15.9% visit Stack Overflow *more* to verify AI answers. Community is the highest-ROI developer channel per 64% of developer-marketing teams (Draft.dev, via compilation — **UNVERIFIED individually**).

**Winning message:** **"Deterministic when it matters. Autonomous where it helps. Traceable everywhere."** Lead with the **DocuSign Flows architecture** — 5 named agent roles inside deterministic Flow control, Salesforce + Snowflake integration, three-layer validation, rigorous same-period A/B vs. human reps. This is the artifact that beats LangGraph on its own argument.

**Non-negotiable content rules for this persona:**
1. Show real code and real traces. Never a screenshot-only demo.
2. **Publish honest hierarchical-vs-sequential guidance.** Conceding the limitation buys more credibility than any claim.
3. Make observability visible in the trial. Do not paywall the thing they most need to evaluate.
4. Document the OSS→AMP boundary plainly: what OSS does, what it doesn't (auth/audit/RBAC), what AMP adds.
5. Ship version-stability and migration notes prominently.

**Channels:** GitHub repo + docs, engineering blog, AI-agent answers (optimize for accurate citation), technical YouTube/conference talks, Discord/community, practitioner newsletters, Hacker News/Reddit organically (never astroturfed — 8% post publicly, but they *read*).
**Content formats:** architecture deep-dives, runnable reference implementations, benchmark/methodology posts with reproducible setups, trace walkthroughs, honest comparison pages, changelog discipline.
**KPI:** sandbox starts, first governed workflow deployed, repo→trial conversion, technical-champion-sourced opportunities.

---

### PERSONA C — "The Gatekeeper" (CISO / CIO / Procurement / CFO / DPO)
**Titles:** CISO, CIO, VP Infrastructure, DPO, Head of Procurement, CFO, FinOps lead, Model-Risk officer
**Firmographics:** Tier 1 concentration; regulated industries especially
**Demographic skew:** 40–60 for CISO/CIO; 30–45 for FinOps/procurement analysts

**Job to be done:** *"Let innovation through without letting risk in — and be able to prove it to auditors, regulators, and the board."*

**Pains:**
- 84% treat security/compliance as non-negotiable (Mayfield)
- Four 2026 CVEs, chainable via prompt injection, with contradictory remediation reporting — **this persona will find them**
- Unclear pricing (31% IDC complaint); opaque execution counting; hidden overage; hard free-tier caps
- Lock-in fears and model/data opacity (34% each, IDC)
- Data residency and sovereignty requirements

**What they need:** documents, not persuasion. **Everything ungated and shareable** — 6sense shows finance/IT/procurement collateral circulates internally through the committee.

**Winning message:** **"Deploy in your VPC. See every action. Approve every risk. Audit every run."**

**Required collateral (all ungated):**
1. Security posture page + CVE disclosure/remediation timeline (post-verification)
2. SOC 2 Type II evidence path; HIPAA scope statement; FedRAMP status *only if documented*
3. AMP Factory VPC/Kubernetes reference architecture + data-flow diagrams
4. RBAC / SAML-OIDC / JIT provisioning / audit-log specification
5. HITL approval-gate and PII-masking runtime-hook documentation
6. **Execution-count definition + workload cost calculator** with overage mechanics stated
7. Portability/exit documentation (Python export, cloud-neutrality) — the anti-lock-in proof
8. Standard security questionnaire pre-fills, DPA, sub-processor list

**Channels:** direct/ABM outreach with document attachments, review sites, procurement portals, AWS Marketplace listing, peer CISO networks, ungated web pages surfaced via AI answers and search.
**KPI:** security-review pass rate, procurement cycle time, pricing-page engagement from target-account domains, reduction in "unclear pricing" loss reasons.

---

### Secondary personas (supporting, not primary spend)
- **The Business Builder / no-code champion** — ops, service, or marketing lead who wants automation without an engineering ticket. Served by the visual editor + copilot; the answer to the 33% talent gap. Message: *"Build it yourself. Export it to Python. Governed by IT."* This persona makes "ease of use" credible without implying ungoverned shadow IT.
- **The OSS Contributor / Community Advocate** — evaluates constantly, buys rarely, influences disproportionately (2.7 evaluators per decision-maker). Served by repo quality, docs, honest changelogs, community responsiveness. **Note the #4783 "not planned" closure is itself a marketing signal to this group** — issue-triage responsiveness is a campaign lever, not just an engineering one.

## 4. Psychographics & Shared Beliefs

Across all three primary personas, the 2026 audience shares a coherent worldview:

- **Verification over authority.** 63% use AI for purchase research but **94% fact-check it** (TrustRadius). Analyst reports influence only 13%, down 63% since 2022. Most influential resources: **product demos, free trials, prior experience, user reviews**. 74% rely on user reviews.
- **Proof-of-work bias.** They want to run it themselves: **70% of CXOs want self-service trials in their own environment** (Mayfield). Demos and trials remain the most influential resources.
- **Anti-hype immunity.** 75% of AI-tool buyers say expectations were met (TrustRadius) — the market is maturing, not disillusioned; but IDC's overpromising complaint (31%) means hyperbole is actively penalized.
- **Governance as enabler, not blocker.** 84% non-negotiable on security; 34% rank it the top selection criterion. They don't want to be talked out of caution — they want caution satisfied quickly.
- **Open-source preference.** 57% prefer building on existing OSS rather than from scratch. OSS credibility is a purchase criterion, not a developer-relations nicety.
- **Capability over price in models; transparency over price in vendors.** Anthropic + OpenAI capture 86% of enterprise LLM API spend (Menlo, ~400 US decision-makers, >$4B spend). Transparent pricing is the #1 vendor demand four consecutive years. Usage-based preference signals exist (9% find per-seat fair / 57% want usage-based / 74% re-compare at renewal) but are **UNVERIFIED secondary** — directionally useful, not citable.
- **Peer-validated and self-directed.** 57% of younger buyers consult peers pre-purchase; under-40s pull 6.8 stakeholders. Only 8% of developers post in public forums — they lurk, verify, and forward privately.

## 5. The Buyer Journey — and Where We Must Show Up

| Stage | Audience behavior (evidence) | Our required presence |
|---|---|---|
| **Day 0 — Pre-existing shortlist** | **92% of eventual winners were on the Day-1 shortlist**; 71% of groups have ≥2 preferred vendors on Day 1; 83% shortlist ≤3 products (6sense; TrustRadius) | Always-on brand + review-site presence *before* intent exists. This is the highest-leverage, most-underfunded stage. |
| **Discovery** | 82% got software recommendations from AI chatbots in 24 months; **51% start research with AI rather than Google**; but 81% use LLMs and only 26% use them to *discover* new vendors — LLMs mostly validate mid-funnel (G2; 6sense) | Structured, factual, citable content: docs, comparison pages, consistent entity facts. Optimize for *accurate* AI answers, not just rankings. |
| **Shortlisting** | **Review sites 38% now edge out AI chatbots 37%** as #1 shortlist influence (G2, June 2026 survey, n=1,038 + 55 interviews) | G2/peer review volume and quality; honest competitor comparisons; respond to negative reviews substantively |
| **Evaluation — the longest stage** | Evaluation is now the longest journey stage (G2); ~11.3-month cycles; 10.9-person committees; 94% fact-check AI claims | Ungated persona-specific proof library; visible-observability sandbox; in-VPC trial path; security & pricing docs |
| **Committee consensus** | Business influence = IT influence; security holds strongest veto; younger buyers pull 6.8 stakeholders | Forwardable assets; multi-threaded nurture; internal-business-case templates |
| **Purchase & onboarding** | 45-day enterprise onboarding; adoption stalls after 1–2 use cases; ~10% functionality used | Adoption playbook content; use-case expansion library; time-to-first-production-workflow tracking |
| **Renewal** | 74% re-compare at renewal **[UNVERIFIED]**; value realization jeopardized by slow adoption | Continuous outcome reporting; ROI dashboards; expansion campaigns |

## 6. Channel & Content Matrix

| Channel | Persona | Purpose | Format | Gate |
|---|---|---|---|---|
| GitHub repo + docs | Builder, OSS advocate | Credibility, evaluation | Reference implementations, honest guidance, changelogs | **Ungated** |
| Engineering blog | Builder | Determinism + integration proof | DocuSign Flows deep-dive, trace walkthroughs, hierarchical-vs-sequential honesty | **Ungated** |
| AI-answer surfaces (LLM citation) | All | Discovery + mid-funnel validation | Structured factual pages, consistent facts, accurate comparisons | **Ungated** |
| G2 / review sites | All | Shortlist entry (#1 influence) | Verified reviews, substantive responses | **Ungated** |
| LinkedIn + exec peer networks | Outcome Owner | Narrative + social proof | AB InBev 30/70 story, PwC governance story | **Ungated** |
| Joint customer webinars / Signal conference | Outcome Owner, Gatekeeper | Third-party verification of vendor numbers | Live customer Q&A | Light reg. acceptable |
| Security & pricing hub | Gatekeeper | Veto removal | Posture page, CVE timeline, VPC architecture, execution definition, cost calculator | **Strictly ungated** |
| Guided sandbox / free tier | Builder, Business Builder | Self-service proof (70% demand) | 50-exec tier + enterprise sandbox, observability visible | Product signup only |
| AWS Marketplace | Gatekeeper, procurement | Frictionless procurement | Existing $99 contract listing + enterprise path | N/A |
| Community / Discord | Builder, OSS advocate | Peer validation, highest-ROI dev channel | Responsive issue triage, office hours | Open |
| ABM / direct outreach | Tier 1 committee | Multi-threading | Persona-matched document bundles | **Ungated attachments** |
| Partner channels (PwC, IBM, NVIDIA; Arize, Databricks, Galileo, HPE) | Outcome Owner, Builder | Borrowed trust + reach | Co-authored architecture content, joint offers | Varies |

**Universal rule: gate nothing a committee needs to forward.** 6sense's finding is unambiguous — gated finance/IT/procurement collateral dies in the inbox of one person instead of circulating to ten.

## 7. Message Architecture by Persona

**Master thesis:** *From demo to production — governed.*

| Persona | Primary message | Proof | Call to action |
|---|---|---|---|
| Outcome Owner | "Autonomy at Fortune-500 scale, with the brakes on." | AB InBev 20M tickets, 30/70 split, ~$30B decisions influenced; PwC ROI measurement | Book a joint customer briefing |
| Builder | "Deterministic when it matters. Traceable everywhere." | DocuSign 5-agent Flows architecture, Salesforce/Snowflake, three-layer validation, A/B vs. human reps | Run the reference implementation in the sandbox |
| Gatekeeper | "Your VPC. Your policies. Every action audited." | AMP Factory, RBAC/audit/HITL/PII masking, SOC 2 Type II, execution definition + calculator | Download the security & pricing pack (no form) |
| Business Builder | "Build it yourself. Export it to Python. Governed by IT." | Visual editor → Python export | Start free (50 executions/mo) |

**Competitive positioning line (internal):** *Faster to production than LangGraph. Lighter and more cloud-neutral than the Microsoft stack. Governed in a way pure OSS is not.*

## 8. Objection-Handling Library (campaign-wide)

| Objection | Source | Approved response posture |
|---|---|---|
| "You had four CVEs in 2026" | CERT VU#221883 | **Do not deny or deflect.** Publish disclosure + remediation timeline once verified; explain sandbox/isolation architecture and AMP Factory containment. Transparency is the only viable play. |
| "Observability is paywalled" | Cybernews 2026; Reddit **[Historical]** | Make tracing visible in evaluation; state the OSS/AMP boundary plainly |
| "I can't predict my bill" | Lindy Sep 2026; Cybernews | Execution definition + calculator + stated overage mechanics |
| "Agents drift / hierarchical mode is unreliable" | GitHub #4783; Towards AI 2026 | Lead with Flows determinism; publish honest hierarchical-vs-sequential guidance |
| "OSS has no auth/audit/RBAC" | Cybernews; Atlan | Correct — that is precisely what AMP is for. Frame as a designed boundary, not a gap |
| "LangGraph gives me more control" | Towards AI 2026 | Concede control; win on time-to-production (3-day demo vs. 10–14 engineer-days) and business-user access |
| "We're a Microsoft shop" | CrewAI comparison page | If truly Entra/.NET-standardized, deprioritize. Otherwise target hybrid/multi-cloud Python seams — **no naive lock-in attacks** (Agent 365 is cross-cloud) |
| "65% of Fortune 500 sounds inflated" | Vendor-reported, includes OSS | Attribute always; distinguish OSS usage from paid enterprise deployment; offer reference calls |
| "Every AI vendor overpromises" | IDC 31% | Modest, specific, verifiable numbers. The 30/70 split is our best weapon precisely because it isn't 100%. |

## 9. What Would Make This Audience Reject Us

1. Launching awareness spend before the CVE and pricing gates are cleared.
2. Gating security or pricing information.
3. Leading with speed/time-to-value — the criterion buyers rank **last (2%)**.
4. Autonomy-only demos with no determinism, HITL, or trace visibility.
5. Unattributed vendor statistics, or the prohibited claims in Part I §6.
6. Stale "vs. AutoGen" comparisons (repo archived 2026-11-20) — instantly signals we're not current.
7. Astroturfing developer communities, or ignoring issues like #4783 while marketing "community."
8. Treating the buyer as one person instead of ten.

---

# PART III — IMMEDIATE NEXT ACTIONS

| # | Action | Owner | Blocking? |
|---|---|---|---|
| 1 | Resolve CVE remediation status vs. CERT VU#221883 + CrewAI GitHub releases | Client engineering + analyst | **Yes** |
| 2 | Obtain written execution-count definition + overage pricing; commission cost calculator | Client product/finance + agency | **Yes** |
| 3 | Secure AB InBev, PwC, DocuSign sign-off on all numbers; propose joint verification webinar | Client marketing + agency | **Yes** |
| 4 | Collect SOC 2 Type II / HIPAA / FedRAMP documentation | Client security | **Yes** for compliance claims |
| 5 | Request first-party 2026 community/channel analytics (search budget exhausted) | Client | No — informs channel weighting |
| 6 | Verify G2 usage-based-pricing and JetBrains/Draft.dev originals before citation | Analyst | No — citation hygiene |
| 7 | Retire all AutoGen-era battlecards; rebuild vs. LangGraph & MAF from live pricing pages | Agency | **Yes** for competitive content |
| 8 | Confirm Series B status or strike all financial messaging | Client | **Yes** for financial claims |
| 9 | Confirm undated blog publication dates | Client content | No |
| 10 | Align on KPI definitions, especially Day-1 shortlist measurement via win/loss interviews | Joint | No |

---

## Closing Strategic Statement

The brief asks us to sell ease of use, scalability, and integration to tech-savvy enterprise decision-makers using success stories. The research tells us how to make that brief actually convert:

**Sell those three things as the consequences of governance, not as alternatives to it.** The audience is a ten-person committee, eleven months long, that trusts reviews and trials over analysts and ads, fact-checks 94% of what AI tells it, ranks security first and time-to-value last, and has a documented, specific set of objections to this exact brand.

We win by being the most **verifiable** vendor in the category — ungated security and pricing, visible observability in trial, deterministic architecture shown in real code, and three flagship stories told with modest, attributable numbers. AB InBev's *30% autonomous / 70% human-in-the-loop* is worth more to this campaign than any 100% claim could ever be, because it is the kind of number a skeptical committee believes.

That is the campaign: **from demo to production — governed.** Everything in the brief lives inside it.

## 营销策略

### name

From Demo to Production — Governed: CrewAI Enterprise Agent Build & Runtime Campaign (FY2026–27)

### tatics

- STRATEGIC THESIS & POSITIONING — Master campaign thesis: 'From demo to production — governed.' CrewAI is the enterprise agent build-and-runtime where business teams and engineers build together, and platform teams govern centrally — so agents ship to production and stay there. Internal competitive positioning line: faster to production than LangGraph, lighter and more cloud-neutral than the Microsoft stack, governed in a way pure OSS is not. Winning lane = cloud-neutral, Python-first, AI-native middle path.
- PILLAR RE-SEQUENCING (brief honored, order corrected) — The brief's three pillars are table stakes, not differentiators; deliver them wrapped inside a trust-and-proof architecture. Ease of use → 'Business and engineering build together' (no-code visual editor exporting to real Python; closes the 33% talent-gap barrier without creating shadow IT). Integration → 'Agents that live inside your systems' (governed Salesforce/Snowflake/existing-stack connectors; answers the #1 scaling barrier at 35% and #1 IDC complaint at 34%). Scalability → 'Proven at Fortune-500 volume, with the brakes on' (~450M executions/month; AB InBev 20M tickets/year at 30% full autonomy + 70% HITL). Added fourth pillar Trust → 'Nothing runs that you can't see, trace, approve, or audit' (Control Plane, RBAC, audit logs, HITL gates, PII masking, VPC deployment). Sell all three brief pillars as consequences of governance, never as alternatives to it.
- DO NOT LEAD WITH SPEED — CrewAI's own 2026 State of Agentic AI survey (2026-02-11, n=500 execs at $100M+/5,000+ employee firms) ranks selection criteria security & governance 34% > integration ease 30% > reliability/performance 24% > time-to-value/ROI last at 2%. Leading with 'build agents in minutes' speaks to the criterion buyers care least about. Lead with governed integration into systems they already run; let speed be the pleasant surprise.
- WORKSTREAM A — TRUST & TRANSPARENCY FOUNDATION (LAUNCH PREREQUISITE, NOT PHASE TWO): Resolve the four 2026 CVEs' remediation status (CERT/CC VU#221883: CVE-2026-2275 sandbox-fallback RCE, -2285 arbitrary local file read, -2286 SSRF in RAG search tool, -2287 Docker-liveness fallback RCE; chainable via prompt injection) against primary sources — CERT lists only 2 of 4 addressed as of 2026-05-20 while Atlan (2026-09-18) claims all four fixed and Code Interpreter removed. This contradiction is UNVERIFIED and is a HARD LAUNCH GATE. No security messaging until resolved.
- PUBLISH AN UNGATED SECURITY POSTURE PAGE — patch/disclosure timeline, SOC 2 Type II evidence path, HIPAA scope statement, AMP Factory VPC/Kubernetes reference architecture, data-flow diagrams, PII-masking runtime-hook documentation, RBAC/SAML-OIDC/JIT provisioning/audit-log specification, HITL approval-gate documentation, portability/exit documentation (Python export, cloud-neutrality) as anti-lock-in proof, plus pre-filled security questionnaires, DPA and sub-processor list. Rationale: 84% of CXOs treat security/compliance as non-negotiable (Mayfield 2026, n=266); security/privacy hold the strongest committee veto.
- FIX PRICING TRANSPARENCY AS A MARKETING ACT — Publish a public definition of 'one workflow execution' for multi-step crews, state overage mechanics explicitly, and ship a workload cost calculator with worked examples at three scales. Transparent pricing is buyers' #1 vendor demand for four consecutive years (TrustRadius 2026 B2B Buying Disconnect, published 2026-07-15); unclear pricing is a 31% IDC complaint; CrewAI's execution counting is publicly undefined and overage unit price hidden. This simultaneously neutralizes LangSmith's fully public pricing advantage ($39/seat/mo + $1.00/LSU resource metering after the July 2026 repricing). HARD LAUNCH GATE.
- OBSERVABILITY-IN-TRIAL — Make tracing visible during evaluation (final prompts, tool calls, task duration) to directly rebut the documented 'observability paywall' objection (Cybernews 2026 review; Reddit ~mid-2025). Do not paywall the thing technical evaluators most need to assess. State the OSS/AMP boundary plainly rather than defending it.
- HONEST ENGINEERING GUIDANCE AS CREDIBILITY LEVER — Publish hierarchical-vs-sequential trade-off guidance, drift containment via Flows, hierarchical fan-out cost implications, the GitHub #4783 delegation-bug context (closed 'not planned', Mar 2026), OSS security boundaries (no built-in auth/audit/RBAC, local-storage memory, cross-Crew memory silos) framed as a designed boundary that AMP exists to close, and prominent version-stability/migration notes. Conceding limitations buys more credibility with this audience than any claim.
- WORKSTREAM B — THREE-TRACK PERSONA CONTENT SYSTEM FOR A 10.9-PERSON COMMITTEE: Track A 'The Outcome Owner' (COO/VP Ops/CDO/business-line C-level/CAIO; co-equal economic buyer at 62% influence) — message 'Autonomy at Fortune-500 scale, with the brakes on'; proof = AB InBev 20M tickets/30-70 split/~$30B decisions influenced + PwC ROI measurement discipline; CTA = book a joint customer briefing. Track B 'The Builder' (Head of AI/ML Platform, Director AI Engineering, Principal/Staff Engineer, ML Architect) — message 'Deterministic when it matters. Autonomous where it helps. Traceable everywhere.'; proof = DocuSign 5-agent Flows architecture, Salesforce+Snowflake, three-layer validation, same-period A/B vs human reps; CTA = run the reference implementation in the sandbox. Track C 'The Gatekeeper' (CISO/CIO/DPO/Procurement/CFO/FinOps/Model-Risk) — message 'Your VPC. Your policies. Every action audited.' / 'Deploy in your VPC. See every action. Approve every risk. Audit every run.'; proof = AMP Factory, RBAC/audit/HITL/PII masking, SOC 2 Type II, execution definition + calculator; CTA = download the security & pricing pack (no form).
- SECONDARY PERSONA TRACKS — 'The Business Builder' (ops/service/marketing no-code champion): 'Build it yourself. Export it to Python. Governed by IT.' — makes ease-of-use credible without implying ungoverned shadow IT; CTA = start free (50 executions/mo). 'The OSS Contributor / Community Advocate': evaluates constantly, buys rarely, influences disproportionately (~2.7 evaluators per decision-maker); served by repo quality, docs, honest changelogs and responsive issue triage — treat issue-triage responsiveness as a marketing lever, not just an engineering one.
- UNGATED-BY-DEFAULT RULE — Gate nothing a committee needs to forward. 6sense (2026-11-02, n=4,611) shows finance/IT/procurement collateral circulates internally; gated assets die in one inbox instead of reaching ten stakeholders. Every asset must survive being pasted into a Slack or Teams thread by someone other than its intended recipient. Only product signup and light webinar registration are acceptable gates.
- WORKSTREAM C — WIN THE DAY-1 SHORTLIST: 92% of eventual winners were on the buyer's Day-1 shortlist and 71% of buying groups have ≥2 preferred vendors on Day 1 (6sense); 83% shortlist ≤3 products (TrustRadius). Run always-on brand and review-site presence BEFORE intent exists — the highest-leverage, most-underfunded stage. Prioritize verified G2 and peer-review volume/quality (review sites 38% now edge out AI chatbots 37% as #1 shortlist influence — G2 AI Search Insight Report, June 2026 survey, n=1,038 + 55 interviews, published 2026-07-22) and respond substantively to negative reviews.
- AI-ANSWER SURFACE OPTIMIZATION (AEO/GEO) — 82% of buyers got software recommendations from AI chatbots in 24 months and 51% start research with AI rather than Google; but 81% use LLMs while only 26% use them to discover new vendors (LLMs mostly validate mid-funnel), and 94% fact-check AI output (TrustRadius). Build structured, factual, citable pages — docs, comparison pages, consistent entity/fact hygiene across site, blog, GitHub and third-party profiles — optimized for ACCURATE citation rather than rankings alone. Developers behave identically: 69.9% ask AI agents, 43.7% go straight to maintained repos, 48% trust AI only when easily verifiable (Stack Overflow 2026, n=30,903, 169 countries).
- WORKSTREAM D — SELF-SERVICE EVALUATION PATH: Promote the free 50-execution/month tier as a genuine trial plus a guided enterprise sandbox with observability visible, and a documented route to AMP Factory for in-VPC evaluation. 70% of CXOs want self-service trials in their own environment before committing (Mayfield 2026); product demos, free trials, prior experience and user reviews remain the most influential resources (TrustRadius 2026). Instrument sandbox-start → first governed production workflow as the campaign's signature conversion.
- WORKSTREAM E — FLAGSHIP STORY AMPLIFICATION IN THREE FORMAT FAMILIES (executive narrative / architecture deep-dive / joint live verification): (1) AB InBev — economic-buyer story: dozens of production use cases on AMP; contact center handling 20M tickets/year, previously 100% human, now 30% fully autonomous and 70% human-in-the-loop; AI influences ~$30B of decisions annually; 'multi-million-dollar' profit impact (no precise figure published); attributed to CTO & Strategy Officer David Almeida at CrewAI Signal. The 30/70 split is our single most persuasive artifact because it is ambitious AND modest — it reads as truth to a skeptical committee. (2) PwC — CIO/CAIO governance story: CrewAI as foundational layer of PwC's global agent operating system, 'not a pilot, a full enterprise deployment'; proprietary-language code-generation accuracy ~10% → 70%+ (use absolute figures, never '700%+' as a headline); major long-document turnaround reduction; PwC uses CrewAI monitoring (task duration, tool selection, human-vs-agent effort) to prove ROI internally. Caveats: case page undated; PwC's own 2025-03-27 agent-OS press release does not mention CrewAI; no dollar ROI published. PwC is simultaneously customer and enterprise partner — a channel asset as well as a story. (3) DocuSign — technical-champion story: earliest Flows adopter; 5-agent architecture (Identifier/Researcher/Composer/Validator/Orchestrator) inside deterministic Flow control; Salesforce + Snowflake integration; three-layer validation (LLM-as-judge, source-grounded hallucination checks, API quality scoring); rigorous same-period A/B vs human sales outreach cut research time from hours to minutes with open/reply/conversion matching or exceeding human reps (no percentages published). This is the direct rebuttal to LangGraph's reliability attack.
- PROOF-ASSET GOVERNANCE — Tier 1 (flagship, usable only with written customer sign-off): AB InBev, PwC, DocuSign. Tier 2 (name-drops only, zero quantified claims): PepsiCo, Johnson & Johnson, US DoD, BDO, NTT Data, Experian. All quantitative outcomes are CrewAI-published and unaudited with no customer-side press confirmation found — secure written sign-off and ideally joint-webinar verification before paid amplification.
- PROHIBITED CLAIMS — ENFORCE IN EVERY ASSET: (1) No PepsiCo outcome claims — no dedicated CrewAI case page exists; the circulating PepsiCo×PwC and PepsiCo×Salesforce Agentforce cases belong to other stacks. (2) No '$1B savings + $1B revenue over 5 years' — an anonymous customer's GOAL, not an achieved result. (3) No Series B/valuation figures ($20M, ~$177M post-money, Apr 2026) — conflicting databases, no primary release, UNVERIFIED. (4) No claim that all four CVEs are remediated until resolved against current CERT VU#221883 + CrewAI GitHub releases. (5) No FedRAMP High claim without audit documentation in hand. (6) No '700%+ accuracy improvement' standalone headline — mathematically defensible from 10%→70% but reads as hype to a trust-skeptical audience.
- ATTRIBUTION DISCIPLINE ON SCALE CLAIMS — 'Used by 65% of the Fortune 500' and '~2 billion cumulative agentic executions (~450M/month)' are vendor-reported and unaudited, and 'usage' includes free OSS users — NOT comparable to Microsoft's paid-platform figures (Foundry 80,000+ customers / 80% F500, Ignite 2025, platform-level not MAF-specific). Every use must carry attribution ('CrewAI reports…'). No unqualified superlatives. Distinguish OSS usage from paid enterprise deployment and offer reference calls.
- WORKSTREAM F — LONG-CYCLE, MULTI-THREADED NURTURE: Evaluation cycles run ~11.3 months with ~10.9-person buying groups (6sense); evaluation is now the longest journey stage (G2). Build staged nurture mapped to committee roles rather than a launch spike; supply internal-business-case templates, ROI methodology one-pagers and forwardable PDFs so champions can sell internally. Target ≥3 committee roles engaged per account as the multi-threading threshold.
- POST-SALE ADOPTION & RENEWAL-PROTECTION CAMPAIGN — Enterprises stall after 1–2 use cases and use only ~10% of purchased functionality, with adoption stretching from weeks to six months and jeopardizing renewal-time value realization (CrewAI, Apr 2026). Ship an adoption playbook, use-case expansion library, continuous outcome reporting and ROI dashboards; track use-case count per account and time-to-first-production-workflow. Expansion revenue is the second half of this campaign's ROI.
- COMPETITIVE BATTLECARD REFRESH — RETIRE ALL 'vs. AutoGen' MATERIAL IMMEDIATELY: AutoGen and Semantic Kernel merged into Microsoft Agent Framework (MAF 1.0 GA 2026-04-02) and the AutoGen repo was archived 2026-11-20 with no further bug/security fixes. Stale comparisons instantly signal we are not current. Re-verify live competitor pricing pages at every refresh — LangChain repriced in July 2026 (abandoned $0.001/node → $0.005/agent-run in favor of $1.00/LSU resource-time metering) yet many third-party articles still cite obsolete per-node pricing.
- BATTLECARD: vs. LangChain/LangGraph + LangSmith — Concede control graciously; win on time-to-production (3-day demonstrable CrewAI demo vs ~10–14 engineer-days for novice teams, Towards AI 2026) and business-user accessibility; even LangChain's own framework guide (2026-06-06) concedes CrewAI wins fast role-based prototyping. MUST showcase Flows' deterministic orchestration (the DocuSign pattern), never autonomous crews alone — otherwise we walk into their strength (deterministic graph execution, native state persistence, first-class HITL interrupt/resume, ~18,000 healthcare intakes over 6 months with zero unexpected-path incidents). Attack their 3-variable billing forecast (seats + trace volume + deployment resources) and the fact that self-hosting is Enterprise-tier-only.
- BATTLECARD: vs. Microsoft Agent Framework + Azure AI Foundry + Agent 365 — Target hybrid/multi-cloud and Python-first shops; do NOT run naive lock-in attacks, because Agent 365 (GA 2026-05-01, $15/user/mo or M365 E7 bundle) explicitly governs AWS Bedrock and Google Cloud agents and neutralizes that line. Attack weight-of-stack and framework youth factually (MAF GA April 2026, thin independent production track record) and per-user pricing versus usage-based preference signals. Deprioritize deeply Microsoft-standardized .NET/Entra shops with Agent 365 already deployed.
- OBJECTION-HANDLING LIBRARY (campaign-wide, mandatory in sales enablement) — 'You had four CVEs in 2026': do not deny or deflect; publish disclosure + remediation timeline once verified and explain sandbox/isolation architecture and AMP Factory containment. 'Observability is paywalled': make tracing visible in evaluation and state the OSS/AMP boundary plainly. 'I can't predict my bill': execution definition + calculator + stated overage mechanics. 'Agents drift / hierarchical mode is unreliable': lead with Flows determinism and publish honest hierarchical-vs-sequential guidance. 'OSS has no auth/audit/RBAC': correct — that is precisely what AMP is for; frame as a designed boundary, not a gap. 'LangGraph gives me more control': concede control, win on time-to-production and business-user access. 'We're a Microsoft shop': deprioritize if truly Entra/.NET-standardized, otherwise target hybrid/multi-cloud Python seams. '65% of Fortune 500 sounds inflated': attribute always, distinguish OSS from paid deployment, offer reference calls. 'Every AI vendor overpromises': modest, specific, verifiable numbers — the 30/70 split is our best weapon precisely because it isn't 100%.
- ACCOUNT TARGETING TIERS — Tier 1 Primary: 5,000+ employees, $100M+ revenue, existing AI budget, Python present in the stack, hybrid/multi-cloud → full committee ABM campaign. Tier 2 Secondary: 1,000–4,999 employees scaling beyond 1–2 pilots with strong engineering → technical-champion-led bottom-up OSS→AMP motion. Tier 3 Opportunistic: 250–999 with sophisticated AI teams and non-Microsoft standardization → self-serve + community-led. Technographic sweet spot: Python-first culture, hybrid/multi-cloud, already running OSS AI tooling (57% prefer building on existing OSS), existing Salesforce/Snowflake/Databricks footprint, and stalled between pilot and production — the demo-to-production gap is our best qualifier.
- VERTICAL PRIORITIZATION (inferred from proven references) — Professional services/consulting (PwC); CPG & beverage manufacturing (AB InBev); SaaS/e-signature/legal-tech (DocuSign); adjacent regulated verticals where AMP Factory + HITL resonate: financial services/data (Experian, BDO), healthcare/pharma (J&J, HIPAA claim), IT services (NTT Data), and public sector/defense (US DoD — CONTINGENT on FedRAMP evidence).
- DEVELOPER-MARKETING NON-NEGOTIABLES — Show real code and real traces, never screenshot-only demos; ship runnable reference implementations and reproducible benchmark methodologies; maintain changelog and migration discipline; document the OSS→AMP upgrade path plainly. Never astroturf Hacker News/Reddit — only 8% of developers post in public forums but they read, lurk, verify and forward privately (Stack Overflow 2026). Community is the highest-ROI developer channel per 64% of developer-marketing teams (Draft.dev 2026, via DevMarkLab compilation — UNVERIFIED individually, cite cautiously).
- PARTNER CO-MARKETING — Activate enterprise partners IBM, PwC and NVIDIA and ecosystem partners Arize, Databricks, Galileo and HPE for borrowed trust and reach: co-authored architecture content, joint offers, integration showcases and marketplace listings. PwC's dual customer/partner status makes it the highest-leverage co-marketing asset.
- PROCUREMENT-FRICTION REMOVAL — Maintain and promote the AWS Marketplace path (existing $99/mo contract: 100 executions, 2 live crews, 5 seats) alongside the custom Enterprise path with 45-day onboarding and dedicated Slack/Teams support; supply contract-ready terms, exit/portability documentation and pre-filled security questionnaires to shorten legal/procurement gates.
- GENERATIONAL & BEHAVIORAL TARGETING NOTE — Millennials + Gen Z are now 71% of B2B buyers (up from 64% in 2022, 2025 baseline); under-40 decision-makers pull in 6.8 stakeholders on average vs 3.5 for older execs, and 57% of younger buyers consult peers pre-purchase (Sopro). The audience is tech-savvy by default, digitally self-directed, peer-validated and allergic to gated hype — design for self-service verification and private forwarding, not for sales-assisted persuasion.
- PRE-LAUNCH VERIFICATION GATES (blocking) — (1) Resolve CVE status vs CERT VU#221883 + GitHub releases [client engineering + analyst]; (2) obtain written execution-count definition + overage pricing and commission the cost calculator [client product/finance + agency]; (3) secure AB InBev/PwC/DocuSign sign-off on all numbers and propose a joint verification webinar [client marketing + agency]; (4) collect SOC 2 Type II / HIPAA / FedRAMP documentation [client security]; (5) retire AutoGen-era battlecards and rebuild vs LangGraph & MAF from live pricing pages [agency]; (6) confirm Series B status or strike all financial messaging [client]. Non-blocking: request first-party 2026 community/channel analytics (search budget exhausted); verify G2 usage-based-pricing (9%/57%/74%) and JetBrains/Draft.dev originals before citation; confirm undated blog publication dates; align KPI definitions, especially Day-1 shortlist measurement via win/loss interviews.
- REJECTION RISKS TO ACTIVELY AVOID — Launching awareness spend before CVE and pricing gates clear; gating security or pricing information; leading with speed/time-to-value (ranked last at 2%); autonomy-only demos with no determinism, HITL or trace visibility; unattributed vendor statistics or any prohibited claim; stale 'vs. AutoGen' comparisons; astroturfing developer communities or ignoring issues like #4783 while marketing 'community'; treating the buyer as one person instead of ten.

### channels

- GitHub repository + official documentation (ungated) — Builder and OSS-advocate credibility engine; reference implementations, honest guidance, changelogs. 48.2% of developers evaluate/recommend/shortlist tools and 43.7% go straight to maintained repos (Stack Overflow 2026, n=30,903).
- CrewAI engineering blog (ungated) — DocuSign Flows architecture deep-dive, trace walkthroughs, hierarchical-vs-sequential honesty, production lessons, reproducible benchmarks.
- AI-answer surfaces / LLM citation optimization (ungated) — ChatGPT, Claude, Perplexity, Gemini and AI coding agents as discovery and mid-funnel validation layer; 82% of buyers received chatbot software recommendations, 51% start research with AI, 69.9% of developers ask AI agents; optimize for accurate, verifiable citation.
- G2 and peer software review sites (ungated) — #1 shortlist influence at 38% vs AI chatbots 37% (G2, June 2026 survey); verified review acquisition program plus substantive responses to negative reviews; 74% of buyers rely on user reviews.
- Organic search / SEO + structured factual comparison pages (ungated) — honest CrewAI vs LangGraph and CrewAI vs Microsoft Agent Framework pages built for both search and LLM citation; consistent entity and fact hygiene across all properties.
- LinkedIn (organic + paid ABM) and executive peer networks — Outcome Owner narrative and social proof: AB InBev 30/70 autonomy story, PwC governance and ROI-measurement story; committee-role targeting across ~11 roles.
- Joint customer webinars and the annual CrewAI Signal conference — third-party live verification of vendor-reported numbers with named customer executives (e.g., AB InBev CTO & Strategy Officer David Almeida); light registration acceptable; also serves Gatekeepers.
- Ungated Security & Pricing Hub on crewai.com — security posture page, CVE disclosure/remediation timeline, SOC 2 Type II evidence path, AMP Factory VPC/Kubernetes reference architecture, RBAC/SSO/audit-log specs, HITL and PII-masking docs, execution-count definition, workload cost calculator, portability/exit documentation, DPA and sub-processor list. STRICTLY UNGATED.
- Guided enterprise sandbox + free tier (50 executions/month) with observability visible — self-service proof path; 70% of CXOs want trials in their own environment (Mayfield 2026); product signup only gate; documented route to in-VPC evaluation via AMP Factory.
- AWS Marketplace — frictionless procurement path ($99/mo contract listing: 100 executions, 2 crews, 5 seats) plus enterprise contract routing for procurement and finance personas.
- Developer community / Discord + GitHub issue triage + office hours — peer validation and the highest-ROI developer channel per 64% of developer-marketing teams (Draft.dev 2026, UNVERIFIED compilation); responsiveness treated as a marketing lever.
- Account-based marketing / direct outreach to Tier 1 committees — persona-matched, ungated document bundles designed for internal forwarding; multi-threading to ≥3 committee roles per account.
- Partner channels — IBM, PwC, NVIDIA (enterprise partners) and Arize, Databricks, Galileo, HPE (ecosystem partners): co-authored architecture content, joint offers, integration showcases and marketplace presence.
- Technical YouTube, conference talks and practitioner newsletters — Builder-facing architecture and trace walkthrough content; developer-audience reach without hype.
- Hacker News / Reddit (organic participation only, never astroturfed) — developers lurk, verify and forward privately; only 8% post publicly but readership drives peer validation.
- Email nurture / lifecycle marketing — staged, role-mapped sequences spanning the ~11.3-month evaluation cycle, plus post-sale adoption and use-case-expansion campaigns protecting renewal-time value realization.
- Customer case-study library on crewai.com (ungated) — AB InBev, PwC and DocuSign in three format families: 2-page executive outcome briefs, customer-narrated video, and architecture deep-dives; forwardable PDFs built for committee circulation.
- Analyst and industry recognition surfaces (secondary, low weighting) — Enterprise Tech 30 selection two consecutive years used as credibility garnish only; analyst reports influence just 13% of buyers, down 63% since 2022 (TrustRadius 2026).
- Sales enablement / internal battlecard and objection-handling distribution — refreshed vs LangGraph and vs Microsoft Agent Framework cards (all AutoGen material retired), proof-asset governance rules and prohibited-claims list enforced across every customer-facing team.

### KPIs

- LEADING — Day-1 shortlist inclusion rate, measured via structured win/loss interviews. Rationale: 92% of eventual winners were on the buyer's Day-1 shortlist (6sense, 2026-11-02). Primary campaign effectiveness indicator; target steady quarter-over-quarter improvement.
- LEADING — Review-site volume and quality: net new verified G2/peer reviews per quarter, average rating, category ranking, and response rate/quality on negative reviews. Rationale: review sites (38%) now edge out AI chatbots (37%) as #1 shortlist influence (G2, 2026-07-22); 74% of buyers rely on user reviews.
- LEADING — AI-answer citation accuracy and share of voice: percentage of sampled LLM answers about CrewAI that are factually correct, current (no AutoGen-era framing), and correctly attributed; frequency of CrewAI citation in category queries. Rationale: 51% start research with AI, 94% fact-check it.
- LEADING — Ungated security & pricing hub engagement from target-account IT/finance/procurement domains: unique company-domain sessions, depth (CVE timeline, VPC architecture, cost-calculator completions), and internal-forwarding indicators. Proxy for committee circulation behavior (6sense).
- LEADING — Cost-calculator completion rate and execution-definition page views; reduction in 'unclear pricing' cited as a loss reason. Rationale: transparent pricing is the #1 vendor demand four consecutive years (TrustRadius 2026-07-15); unclear pricing is a 31% IDC complaint.
- LEADING — Persona-track content engagement split by committee role (Outcome Owner / Builder / Gatekeeper / Business Builder), measuring whether all three primary tracks are actually being consumed rather than one hero message.
- LEADING — Developer/OSS funnel health: repo stars and forks trajectory (baseline 40k stars / 5.2k forks at Oct 2025 GA — historical), docs engagement, reference-implementation runs, median issue-triage response time and reopen/closure quality (explicitly tracking perception repair around #4783).
- MID-FUNNEL — Sandbox and free-tier trial starts (50-execution tier + guided enterprise sandbox), and repo→trial conversion rate. Rationale: 70% of CXOs want self-service trials in their own environment (Mayfield 2026); demos and trials are the most influential evaluation resources.
- MID-FUNNEL — SIGNATURE CONVERSION: trial/sandbox start → first governed production workflow deployed, plus median time-to-first-production-workflow. This directly measures the campaign thesis (the demo-to-production gap where prototyping tools outnumber production tools ~10:1).
- MID-FUNNEL — In-VPC evaluation requests (AMP Factory) initiated and completed — the Gatekeeper unlock metric for regulated and data-sovereign accounts.
- MID-FUNNEL — Multi-threaded account coverage: percentage of target accounts with ≥3 distinct committee roles engaged (benchmark: 10.9-person buying groups; under-40 decision-makers pull 6.8 stakeholders).
- MID-FUNNEL — Technical-champion-sourced opportunities: count and value of pipeline where a Builder persona initiated or influenced entry (48.2% of developers evaluate/recommend tools; ~2.7 evaluators per decision-maker).
- MID-FUNNEL — Executive/joint customer webinar attendance and post-webinar opportunity creation; number of flagship customers participating in live verification (AB InBev, PwC, DocuSign).
- MID-FUNNEL — Security-review pass rate and average security/procurement cycle time; percentage of deals stalled at infosec/DPO/legal gate. Rationale: security holds the strongest committee veto and 84% of CXOs treat compliance as non-negotiable.
- MID-FUNNEL — Partner-sourced and partner-influenced pipeline (IBM, PwC, NVIDIA, Arize, Databricks, Galileo, HPE) and AWS Marketplace transaction volume.
- LAGGING — Enterprise qualified pipeline created and closed-won ARR from Tier 1 (5,000+ employees / $100M+ revenue) accounts; blended and per-channel CAC.
- LAGGING — Sales cycle length versus the 11.3-month market benchmark (6sense), and win rate versus LangGraph and Microsoft Agent Framework in competitive deals.
- LAGGING — Loss-reason mix shift: measurable decline in losses attributed to security concerns, pricing opacity, observability gaps and reliability/drift objections — the direct test of the trust-repair workstream.
- LAGGING — Post-sale adoption depth: use-case count per account versus the documented 1–2 use-case stall pattern, and percentage of purchased functionality utilized versus the ~10% baseline (CrewAI, Apr 2026).
- LAGGING — Net revenue retention, expansion revenue and renewal rate; onboarding completion within the 45-day enterprise window; documented customer ROI outcomes published per quarter.
- GOVERNANCE / COMPLIANCE KPI (tracked weekly, zero-tolerance) — Percentage of published assets carrying required attribution on vendor-reported figures ('CrewAI reports…'); count of prohibited-claim violations (target: zero) across PepsiCo outcomes, the $1B goal figure, Series B/valuation, unverified CVE remediation, undocumented FedRAMP High, and '700%+' headlines; percentage of flagship numbers with written customer sign-off before paid amplification.
- LAUNCH-GATE KPI — All six blocking verification gates cleared before any awareness spend deploys: CVE status resolved against CERT VU#221883 + GitHub; execution-count definition and cost calculator published; AB InBev/PwC/DocuSign sign-off secured; SOC 2 Type II / HIPAA / FedRAMP documentation collected; AutoGen-era battlecards retired and rebuilt from live pricing pages; Series B status confirmed or financial messaging struck. Measured as gates-cleared / 6, with a hard requirement of 6/6.

## 营销活动创意

### ideas

- {'name': "The 30/70 Campaign — 'Autonomy With the Brakes On'", 'description': "A flagship executive narrative campaign built on AB InBev's production contact-center transformation: 20 million tickets a year, previously 100% human, now 30% fully autonomous and 70% human-in-the-loop, with AI influencing ~$30 billion of decisions annually (attributed to CTO & Strategy Officer David Almeida at CrewAI Signal; vendor-reported, used only with written customer sign-off). The creative spine is deliberate modesty — hero line '30% fully autonomous. 70% human-in-the-loop. 20 million tickets a year.' — because a number that isn't 100% is the kind a skeptical ten-person committee believes. Assets: a two-page forwardable outcome brief, customer-narrated video, LinkedIn paid ABM sequences, and a joint live-verification webinar where the customer answers questions on the record. Paired with PwC's ROI-measurement discipline (task duration, tool selection, human-vs-agent effort) so outcomes are provable rather than asserted. Expected impact: highest-leverage asset for the Outcome Owner persona (COO/VP Ops/CDO/business-line C-level, co-equal economic buyer at 62% influence); directly answers IDC's finding that 69% of organizations see a gap between AI spend and measurable financial outcomes and the #1 production blocker (quality/trust). Target outcomes: multi-threaded engagement across ≥3 committee roles per account, executive webinar attendance converting to qualified enterprise pipeline, and Day-1 shortlist inclusion (92% of eventual winners were on the Day-1 shortlist, 6sense 2026-11-02). Guardrails: no PepsiCo outcome claims, no '$1B savings + $1B revenue' goal figure, all scale statistics carry 'CrewAI reports…' attribution.", 'audience': 'Economic buyers at medium-to-large enterprises (5,000+ employees, $100M+ revenue): COOs, VPs of Operations, Chief Digital Officers, business-line C-levels, SVPs of Customer Operations and emerging CAIOs — time-poor, outcome-literate, AI-curious but not AI-technical, and burned by overpromising vendors. Priority verticals: CPG/beverage manufacturing, professional services, financial services and IT services.', 'channel': 'LinkedIn (organic + paid ABM targeting ~11 committee roles), executive peer networks, joint customer webinars and the annual CrewAI Signal conference, ungated case-study library and forwardable PDFs on crewai.com, G2/review-site social proof, and email nurture mapped to the ~11.3-month evaluation cycle.'}
- {'name': 'Trace It Yourself — The DocuSign Flows Deep-Dive & Runnable Reference Implementation', 'description': "A technical-champion campaign whose message is 'Deterministic when it matters. Autonomous where it helps. Traceable everywhere.' It rebuilds the DocuSign architecture in public: five named agent roles (Identifier / Researcher / Composer / Validator / Orchestrator) inside deterministic Flow control, Salesforce + Snowflake integration, and three-layer validation (LLM-as-judge, source-grounded hallucination checks, API quality scoring), plus the same-period A/B test against human sales outreach that cut research time from hours to minutes with open/reply/conversion matching or exceeding human reps. Deliverables are working code, not screenshots: a runnable reference implementation in the repo, real trace walkthroughs, reproducible benchmark methodology, and an honest hierarchical-vs-sequential guidance post that concedes fan-out cost, drift and the #4783 delegation-bug context. Observability is made visible during evaluation to rebut the documented paywall objection, and the OSS→AMP boundary (auth, audit, RBAC) is stated plainly as a designed boundary rather than a gap. Expected impact: neutralizes LangGraph's strongest attack (debuggability and deterministic control) by winning on its own argument; converts the ~2.7 evaluators per decision-maker into internal advocates (48.2% of developers evaluate/recommend/shortlist tools, 43.7% go straight to maintained repos — Stack Overflow 2026). Measurable goals: sandbox starts, repo→trial conversion, first governed production workflow deployed, technical-champion-sourced pipeline, and improved issue-triage responsiveness as a perception-repair lever. Competitive framing concedes control graciously and wins on time-to-production (3-day demonstrable demo vs ~10–14 engineer-days, Towards AI 2026). All 'vs. AutoGen' material retired — repo archived 2026-11-20.", 'audience': 'Technical champions and builders: Heads of AI/ML Platform, Directors of AI Engineering, Principal/Staff Engineers, ML Architects and Senior Data Engineers in Python-first, hybrid/multi-cloud engineering orgs (Tier 1 5,000+ and Tier 2 1,000–4,999 employees), plus OSS contributors and community advocates who buy rarely but influence disproportionately. Skew 28–45, GitHub-active, docs-native, AI-assisted daily, allergic to screenshot-only demos.', 'channel': 'GitHub repository and official documentation (ungated), CrewAI engineering blog, guided enterprise sandbox and free 50-execution tier with tracing visible, technical YouTube and conference talks, practitioner newsletters, Discord/community office hours and responsive issue triage, organic-only Hacker News/Reddit participation (never astroturfed), and AI-answer surfaces optimized for accurate citation (69.9% of developers ask AI agents).'}
- {'name': 'Nothing Behind the Form — The Ungated Security & Pricing Transparency Hub', 'description': "A trust-repair campaign treated as a launch prerequisite, not phase two, with the Gatekeeper message 'Deploy in your VPC. See every action. Approve every risk. Audit every run.' It publishes, strictly ungated: a security posture page with the CVE disclosure and remediation timeline for CERT/CC VU#221883 (CVE-2026-2275, -2285, -2286, -2287), SOC 2 Type II evidence path, HIPAA scope statement, AMP Factory VPC/Kubernetes reference architecture and data-flow diagrams, RBAC/SAML-OIDC/JIT provisioning and audit-log specs, HITL approval-gate and PII-masking runtime-hook documentation, portability/exit documentation as anti-lock-in proof, pre-filled security questionnaires, DPA and sub-processor list. Alongside it, pricing transparency as a marketing act: a public definition of 'one workflow execution' for multi-step crews, explicit overage mechanics, and a workload cost calculator with worked examples at three scales. Hard gates before any spend: resolve the CERT-vs-Atlan remediation contradiction against primary sources (no claim that all four CVEs are fixed until verified), publish the execution definition and calculator, and hold FedRAMP High claims until audit documentation is in hand. Expected impact: removes the strongest committee veto (84% of CXOs treat security/compliance as non-negotiable, Mayfield 2026; security & governance is the #1 selection criterion at 34%, CrewAI 2026 survey) and counters the #1 vendor demand four years running — transparent pricing (TrustRadius 2026-07-15) — while neutralizing LangSmith's fully public pricing advantage. Because 6sense shows finance/IT/procurement collateral circulates internally, ungated assets reach ten stakeholders instead of dying in one inbox. KPIs: security-review pass rate, shorter procurement cycles, target-account domain engagement and calculator completions, and a measurable decline in 'unclear pricing' and security loss reasons.", 'audience': 'Gatekeepers with veto power: CISOs and infosec leads, CIOs/VPs Infrastructure, Privacy Officers/DPOs, Legal and Procurement, CFOs and FinOps analysts, AI governance boards and model-risk officers in regulated industries — concentrated in Tier 1 enterprises (5,000+ employees, $100M+ revenue) across financial services/data, healthcare/pharma, professional services and public sector (public sector contingent on FedRAMP evidence).', 'channel': 'Strictly ungated Security & Pricing Hub on crewai.com surfaced via organic search and AI-answer surfaces, ABM/direct outreach with ungated document attachments to full buying committees, AWS Marketplace listing and procurement portals, peer CISO networks, review sites, and partner channels (IBM, PwC, NVIDIA; Arize, Databricks, Galileo, HPE) for borrowed trust.'}
- {'name': 'Ship It in Your Own VPC — The Governed Sandbox Challenge', 'description': "A self-service evaluation campaign built on the insight that 70% of CXOs want trials in their own environment before committing (Mayfield 2026) and that demos, free trials, prior experience and user reviews remain the most influential resources (TrustRadius 2026). Creative premise: 'Don't watch a demo. Ship a governed workflow.' Promotes the free 50-execution/month tier as a genuine trial plus a guided enterprise sandbox with observability visible by default — final prompts, tool calls and task duration exposed — and a documented route to AMP Factory for in-VPC evaluation on the customer's Kubernetes. A guided challenge walks teams from visual-editor build → Python export → governed production workflow, showcasing ease of use ('business and engineering build together'), integration ('agents that live inside your systems' via Salesforce/Snowflake) and scalability as consequences of governance rather than alternatives to it. Includes a Business Builder track — 'Build it yourself. Export it to Python. Governed by IT.' — that makes no-code access credible without implying shadow IT, closing the 33% talent-gap barrier. Expected impact: attacks the campaign's central problem, the demo-to-production gap (prototyping tools outnumber production tools ~10:1), and establishes the signature conversion metric: sandbox start → first governed production workflow, plus median time-to-first-production-workflow. Secondary impact: in-VPC evaluation requests unlock regulated and data-sovereign accounts, and post-sale adoption content (playbook, use-case expansion library, ROI dashboards) counters the documented stall after 1–2 use cases and ~10% functionality utilization that jeopardizes renewal-time value realization.", 'audience': 'Hands-on evaluators and adoption drivers: technical champions (Heads of AI/ML Platform, principal engineers) and Business Builders — operations, customer-service and marketing leads who want automation without an engineering ticket — at Tier 2 (1,000–4,999 employees scaling beyond 1–2 pilots) and Tier 3 (250–999 with sophisticated AI teams), plus Gatekeeper-sponsored in-VPC evaluators at Tier 1. Best qualifier: organizations already stalled between pilot and production, running OSS AI tooling and a Salesforce/Snowflake/Databricks footprint.', 'channel': 'Guided enterprise sandbox and free tier (product signup only gate), GitHub and docs, engineering blog and technical YouTube walkthroughs, Discord/community office hours, LinkedIn and email lifecycle nurture, AWS Marketplace for frictionless procurement ($99/mo contract: 100 executions, 2 crews, 5 seats) with routing to the custom Enterprise path and 45-day onboarding.'}
- {'name': 'Day One — Always-On Shortlist & AI-Answer Presence Program', 'description': "An always-on discovery campaign aimed at the highest-leverage, most-underfunded stage: Day 0, before intent exists. Evidence base: 92% of eventual winners were on the buyer's Day-1 shortlist and 71% of buying groups have ≥2 preferred vendors on Day 1 (6sense 2026-11-02); 83% shortlist ≤3 products (TrustRadius); review sites (38%) have just overtaken AI chatbots (37%) as the #1 shortlist influence (G2, June 2026 survey, published 2026-07-22); 82% of buyers received software recommendations from AI chatbots and 51% start research with AI rather than Google — yet 94% fact-check it. Two coordinated engines: (1) a verified review-acquisition program on G2 and peer sites with substantive, non-defensive responses to negative reviews; (2) AI-answer surface optimization built on structured, factual, citable pages — honest CrewAI vs LangGraph and CrewAI vs Microsoft Agent Framework comparisons, consistent entity/fact hygiene across site, blog, GitHub and third-party profiles, and refreshed battlecards with all AutoGen-era material retired (MAF 1.0 GA 2026-04-02; AutoGen repo archived 2026-11-20). Competitive discipline: against LangGraph, concede control and win on time-to-production and business-user accessibility; against Microsoft, target hybrid/multi-cloud Python seams and attack weight-of-stack and framework youth factually — never naive lock-in attacks, since Agent 365 explicitly governs AWS Bedrock and Google Cloud agents. Expected impact: measurable quarter-over-quarter improvement in Day-1 shortlist inclusion (tracked via win/loss interviews), higher review volume/quality and category ranking, and improved AI-answer citation accuracy and share of voice — optimized for accurate citation, not rankings alone, because LLMs mostly validate mid-funnel (81% use them, only 26% to discover new vendors). Every published figure carries 'CrewAI reports…' attribution; prohibited claims (PepsiCo outcomes, the $1B goal, Series B/valuation, unverified CVE remediation, undocumented FedRAMP High, '700%+' headlines) are enforced at zero tolerance.", 'audience': 'The full ~10.9-person buying committee in medium-to-large enterprises during pre-shortlist and mid-funnel validation — economic buyers, technical champions and gatekeepers alike — with emphasis on millennial and Gen Z decision-makers (now 71% of B2B buyers) who are digitally self-directed, peer-validated (57% consult peers pre-purchase), pull in 6.8 stakeholders on average, and fact-check everything. Deprioritized: deeply Microsoft-standardized .NET/Entra shops with Agent 365 already deployed.', 'channel': "G2 and peer software review sites, AI-answer surfaces (ChatGPT, Claude, Perplexity, Gemini and AI coding agents), organic search and structured comparison pages, GitHub/docs entity hygiene, LinkedIn always-on brand, partner co-marketing (PwC's dual customer/partner status as the highest-leverage asset, plus IBM, NVIDIA, Arize, Databricks, Galileo, HPE), and sales-enablement distribution of refreshed battlecards and the objection-handling library."}

## 最终营销文案

### copies

- {'title': '30% Fully Autonomous. 70% Human-in-the-Loop. 20 Million Tickets a Year.', 'body': "Every AI vendor will tell you their agents can do everything. Here's what one actually does.\n\nAB InBev ran a contact center that was 100% human. Today it handles 20 million tickets a year — 30% fully autonomous, 70% human-in-the-loop. CrewAI reports that AI now influences roughly $30 billion of decisions annually across dozens of production use cases on the AMP platform, with multi-million-dollar profit impact. Those numbers come from AB InBev CTO & Strategy Officer David Almeida, speaking at CrewAI Signal — not from our marketing team.\n\nWe're leading with the 70%, not hiding it. Because a number that isn't 100% is the kind a ten-person buying committee actually believes. Autonomy where it earns trust. Humans where the risk lives. Every action traceable, approvable and auditable.\n\nAnd outcomes you can prove, not assert: PwC uses CrewAI monitoring — task duration, tool selection, human-versus-agent effort — to measure ROI internally. That discipline travels with the platform.\n\nIf your AI spend has outrun your measurable financial outcomes, you're in the majority: IDC finds 69% of organizations see exactly that gap. The blocker isn't ambition. It's quality and trust.\n\nRead the two-page outcome brief. No form, no gate — forward it to your COO, your CFO, your CISO. Then join the live webinar where AB InBev answers your questions on the record, unscripted.\n\nAutonomy at Fortune-500 scale. With the brakes on.\n\n[CrewAI-reported figures; published with customer sign-off.]"}
- {'title': 'Deterministic When It Matters. Autonomous Where It Helps. Traceable Everywhere.', 'body': "You don't need another screenshot demo. You need code you can run and traces you can read.\n\nSo we rebuilt the DocuSign architecture in public. Five named agent roles — Identifier, Researcher, Composer, Validator, Orchestrator — inside deterministic Flow control. Salesforce and Snowflake wired in. Three layers of validation: LLM-as-judge, source-grounded hallucination checks, API quality scoring. Then a same-period A/B test against human sales outreach: research time cut from hours to minutes, with open, reply and conversion rates matching or exceeding human reps.\n\nIt's all in the repo. Runnable reference implementation. Real trace walkthroughs — final prompts, tool calls, task duration, visible during evaluation, not paywalled. Reproducible benchmark methodology you can rerun and disagree with.\n\nAnd the parts vendors usually leave out: an honest hierarchical-versus-sequential guide that concedes fan-out cost and drift, the context around delegation issue #4783, and a plain statement of the OSS→AMP boundary. Open source has no built-in auth, audit or RBAC. That's a designed boundary — AMP exists to close it. We'd rather you hear that from us than discover it in a security review.\n\nLangGraph gives you more control? Fair. We'll concede that graciously and win on getting to production — a demonstrable build in days, not weeks of engineer-time — with business users able to contribute without creating shadow IT.\n\nClone it. Trace it. Break it. Start free with 50 executions a month, or run the guided enterprise sandbox.\n\nFrom demo to production — governed."}
- {'title': 'Nothing Behind the Form: Your VPC, Your Policies, Every Action Audited', 'body': "Security holds the strongest veto on your buying committee. So we stopped putting security information behind a lead-capture form.\n\nThe CrewAI Security & Pricing Hub is ungated. All of it. The disclosure and remediation timeline for CERT/CC VU#221883 (CVE-2026-2275, -2285, -2286, -2287), stated against primary sources — we make no claim that all four are fixed until it's verified. SOC 2 Type II evidence path. HIPAA scope statement. AMP Factory VPC/Kubernetes reference architecture and data-flow diagrams. RBAC, SAML/OIDC, JIT provisioning and audit-log specifications. HITL approval gates and PII-masking runtime hooks. Portability and exit documentation — Python export, cloud-neutral — because anti-lock-in should be provable, not promised. Pre-filled security questionnaires, DPA and sub-processor list.\n\nThen pricing, treated as a marketing act rather than a sales ambush. A public definition of what counts as 'one workflow execution' for multi-step crews. Explicit overage mechanics. A workload cost calculator with worked examples at three scales. Transparent pricing has been buyers' #1 vendor demand four years running; unclear pricing is a 31% complaint in IDC research. We'd rather fix it than pitch around it.\n\nDeploy in your VPC. See every action. Approve every risk. Audit every run.\n\nDownload nothing. Fill out nothing. Paste the link into your Teams thread and let all ten stakeholders read it themselves.\n\n[FedRAMP claims withheld pending audit documentation.]"}
- {'title': "Don't Watch a Demo. Ship a Governed Workflow.", 'body': "Prototyping tools outnumber production tools roughly ten to one. That gap is where most enterprise AI programs quietly stall — one or two pilots, ~10% of purchased functionality ever used, adoption stretching from weeks to six months.\n\nSo here's the challenge instead of the demo.\n\nStart free: 50 executions a month, a genuine trial, not a teaser. Or take the guided enterprise sandbox with observability on by default — final prompts, tool calls, task duration, all exposed while you evaluate. Need it inside your own perimeter? There's a documented route to AMP Factory for in-VPC evaluation on your Kubernetes. 70% of CXOs want to trial in their own environment before committing. Reasonable. Let's do that.\n\nThe guided path takes you from visual-editor build → real Python export → governed production workflow. Business and engineering building together. Agents living inside systems you already run — Salesforce, Snowflake, your existing stack. Scale as a consequence of governance, never an alternative to it.\n\nBusiness Builder track: build it yourself, export it to Python, governed by IT. No engineering ticket. No shadow IT.\n\nProcurement friction removed: an AWS Marketplace listing at $99/month (100 executions, 2 crews, 5 seats), or the custom Enterprise path with 45-day onboarding and dedicated Slack/Teams support.\n\nWe measure ourselves on one number: sandbox start → first governed production workflow. Bring us your stalled pilot.\n\nShip it in your own VPC."}
- {'title': "Day One: Be on the Shortlist Before There's a Shortlist", 'body': "92% of eventual winners were already on the buyer's Day-1 shortlist. 71% of buying groups have two or more preferred vendors before they talk to anyone. 83% shortlist three products or fewer.\n\nWhich means the deal is mostly decided in a room we're not in — unless we're useful before intent exists.\n\nSo this program runs always-on, and it runs ungated. Verified reviews on G2 and peer sites, with substantive, non-defensive responses to the negative ones — review sites now edge out AI chatbots as the #1 shortlist influence, 38% to 37%. And structured, factual, citable pages built for the way people actually research: 82% of buyers have received software recommendations from AI chatbots, 51% start there instead of Google, and 94% fact-check what they're told. We optimize for accurate citation, not just rankings.\n\nHonest comparison pages included. Versus LangGraph: they give you more control — conceded; we win on time-to-production and business-user access. Versus Microsoft Agent Framework: we're lighter, cloud-neutral and Python-first, argued on weight-of-stack and framework youth, not lazy lock-in scare stories. All AutoGen-era material retired — that repo was archived in November 2026 and stale comparisons say more about us than them.\n\nEvery scale figure carries attribution: CrewAI reports. Usage includes free open-source users, and we distinguish that from paid enterprise deployment. Reference calls available.\n\nNo gated hype. No astroturfing. Just facts your committee can verify, forward and defend in a meeting without you in it.\n\nFrom demo to production — governed."}
