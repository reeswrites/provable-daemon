# Prior work and novelty check

> Source: [Notion: Prior work and novelty check](https://www.notion.so/42b3f93ca2bc81568337c6ea3f222b06), copied 2026-12-03.

## 🤖 Claude research (not Rees's words)

Web search done 2026-12-03. All summaries are paraphrased. "Closeness" means how near each work is to the provable-daemon idea: a personal AI fitted to one person, shown (proved where possible, measured otherwise) to be good for them and genuinely consented to, including consent to being changed and daemon-to-daemon communication.

## Closest prior work

1. **Benjamin Lange, "AI Alignment and Fiduciary Obligation" (AAAI/AIES, 2026)** — [arXiv 2608.02660](https://arxiv.org/pdf/2608.02660). Argues the developer-user relationship around AI assistants is fiduciary, and uses the duties of loyalty, care, good faith and candour as alignment criteria. Proposes institutional checks such as monitoring for slow, gradual harms and announcing material changes to the assistant in advance. **Closeness: high** on the "good for you + told about changes" half; it is institutional and legal, with no proofs and nothing on the user's own changing self.
2. **Gabriel, Manzini, Keeling et al., "The Ethics of Advanced AI Assistants" (Google DeepMind, 2024)** — [arXiv 2404.16244](https://arxiv.org/abs/2404.16244). A very long report on assistants that act for one user: value alignment to the individual, wellbeing, manipulation, anthropomorphism, trust, and what happens when many assistants interact with each other. **Closeness: high** in scope (almost every layer of the daemon is named), low in rigor: it maps problems rather than proving or measuring anything.
3. **Carroll, Foote, Siththaranjan, Russell, Dragan, "AI Alignment with Changing and Influenceable Reward Functions" (ICML 2024)** — [PMLR](https://proceedings.mlr.press/v235/carroll24a.html). Formalizes preferences that shift over time and that the AI itself can influence (dynamic-reward MDPs), and shows that standard alignment methods quietly reward the AI for steering what you want. Discusses which notions of "the user's real preferences" survive this. **Closeness: high** on the math of "consent to being changed"; it shows the problem is real and formal, but offers no consent mechanism or per-person evidence.

Runners-up: Stanford HAI's loyalty brief (below); the Guaranteed Safe AI framework (the "prove the envelope" shape); the MIT/OpenAI chatbot RCT (the "measure the content" shape).

## Adjacent work by layer

### Philosophy

- **Shannon Vallor, *The AI Mirror* (Oxford UP, 2024)** — [SSIR review](https://ssir.org/books/reviews/entry/the-ai-mirror-shannon-vallor). Current AI reflects back a statistical average of our past, which risks freezing us instead of helping us become better; she wants technology that supports moral growth. Closeness: medium. Same worry as the daemon (a mirror that shapes you), but a critique, not a design or test.
- **Iason Gabriel, "Artificial Intelligence, Values, and Alignment" (2020)** — [arXiv 2001.09768](https://arxiv.org/abs/2001.09768). Sorts alignment targets (instructions, intentions, revealed preferences, ideal preferences, interests, values) and argues the target must be chosen by a fair process. Closeness: medium. Gives the vocabulary for "aligned to which you?"
- **Coherent Extrapolated Volition (Yudkowsky, 2004)** — [LessWrong wiki](https://www.lesswrong.com/w/coherent-extrapolated-volition). Aim the AI at what people would want if they knew more and had thought longer. Closeness: medium-low. It is the ideal-advisor idea at civilization scale, with no consent or verification story.
- **Giubilini & Savulescu, "The Artificial Moral Advisor" (2018)** — [Oxford Practical Ethics](https://www.practicalethics.ox.ac.uk/node/866991); and **Lara & Deckers, AI as a Socratic assistant for moral enhancement (2020)** — [PDF](https://digibug.ugr.es/bitstream/handle/10481/69779/Lara2021_Article.pdf?sequence=1). An AI that plays the ideal observer for one person, set by that person's own values; the Socratic version asks questions instead of giving verdicts, to protect autonomy. Closeness: medium-high on the concept of a personal ideal advisor; no proofs or measures.
- **L.A. Paul, transformative experience** — [Stanford Encyclopedia entry](https://plato.stanford.edu/entries/transformative-experience/); applied to consent in [psychedelic-therapy consent (PMC)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10254809/). You cannot know in advance what it is like to be the changed you, so ordinary informed consent strains. The psychedelic literature is the best worked example of consenting to a change in your own values. Closeness: medium. Nobody I found has applied this to an always-on AI that changes you slowly.
- **Neurorights: Ienca & Andorno (2017) and follow-ups** — [editorial overview (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8727361); **Nita Farahany, *The Battle for Your Brain* (2023) and her cognitive-liberty essay on generative AI** — [Microsoft AI Anthology](https://unlocked.microsoft.com/ai-anthology/nita-farahany). Proposed rights to cognitive liberty, mental privacy, mental integrity and psychological continuity; Farahany extends cognitive liberty from neurotech to persuasive AI. Closeness: medium. "Psychological continuity" is nearly the daemon's C4 (keeps the self), but stated as a right, not a test.
- **Munindar Singh, "Consent as a Foundation for Responsible Autonomy" (AAAI 2022)** — [arXiv 2203.11420](https://arxiv.org/abs/2203.11420). Conceptual analysis of consent for autonomous agents and a research agenda for modeling it in multiagent systems. Closeness: medium; a bridge from philosophy of consent to formal agent models.

### Science

- **Phang, Fang, Pataranutaporn, Maes et al. (MIT Media Lab + OpenAI), longitudinal RCT of chatbot use (2025)** — [arXiv 2503.17473](https://arxiv.org/html/2503.17473v2). Four-week randomized study: heavier daily use went with more loneliness and emotional dependence, and voice mode's effects depended on usage level. Closeness: medium. The model for how C3 (beneficial) could be measured, but population-level, not per-person.
- **AI companion harm studies** — [Mental Health Impacts of AI Companions (arXiv 2509.22505)](https://arxiv.org/abs/2509.22505); [The Rise of AI Companions (arXiv 2506.12605)](https://arxiv.org/abs/2506.12605). Large-scale analyses of companion-app users (e.g. Replika-type apps) finding both support and dependence/harms. Closeness: low-medium; evidence of the failure modes the daemon must rule out.
- **EUDAIMONIA benchmark (Huang, Zhu, Liu, Fast, Iyer, Jia, 2026)** — [arXiv 2605.30654](https://arxiv.org/pdf/2605.30654). Tests whether models foster harmful intimacy, dependence or prolonged engagement, against a "Social AI Design Code"; violation rates vary widely and more capable models are not reliably better. Closeness: medium. A ready-made check list for the "not manipulative / not engagement-farming" side.
- **Tulpamancy: Samuel Veissière, "Varieties of Tulpa Experiences" (2016)** — [PDF](https://tulpawikia.github.io/files/varieties_of_tulpa_experiences.pdf). Ethnography of people who cultivate a second voice; most report it as helpful, and it sheds light on how a trained inner voice becomes a "someone". Closeness: medium for the phenomenology; I found no study of AI-generated tulpas.
- **Hancock, Naaman & Levy, "AI-Mediated Communication" (JCMC, 2020)** — [Stanford page](https://sml.stanford.edu/publications/2020/ai-mediated-communication-definition-research-agenda-and-ethical-considerations). Defines communication where an AI modifies or generates messages on a person's behalf, and lays out effects on trust, self-presentation and authorship. Closeness: medium for "provable telepathy"; it studies effects, not fidelity guarantees.

### Math and logic

- **Carroll et al. 2024 (above)** — the formal core for influenceable preferences.
- **"The Automated but Risky Game": agent-to-agent negotiation in consumer markets (2025)** — [arXiv 2506.00073](https://arxiv.org/abs/2506.00073). Benchmarks LLM agents bargaining for buyers and sellers; weaker agents lose money for their principals and agents make constraint-breaking deals. Closeness: medium for daemons talking to each other; shows the risk, offers no guarantees.
- **Agent protocol surveys: MCP, ACP, A2A, ANP** — [arXiv 2505.02279](https://arxiv.org/abs/2505.02279); threat model across protocols [arXiv 2602.11327](https://arxiv.org/html/2602.11327v1). Plumbing for agent-to-agent messaging and its security gaps. Closeness: low; infrastructure, not ethics.
- **Personalized alignment survey (2025)** — [arXiv 2503.17003](https://arxiv.org/abs/2503.17003). Methods to fit a model to one user's preferences; mostly short-term preference fitting, little on long-term wellbeing or consent. Closeness: low-medium.

### Assurance

- **Dalrymple, Skalse, Bengio, Russell, Tegmark, Seshia et al., "Towards Guaranteed Safe AI" (2024)** — [arXiv 2405.06624](https://arxiv.org/abs/2405.06624). Safety from three parts: a world model, a formal safety spec, and a verifier that checks the AI against both. Closeness: medium-high in structure (it is the "prove the envelope" idea), but aimed at physical/catastrophic safety, not one person's flourishing.
- **"The BIG Argument for AI Safety Cases" (York, 2025)** — [arXiv 2503.11705](https://arxiv.org/html/2503.11705v3). A whole-system assurance-case pattern for AI, in the safety-engineering tradition. Closeness: medium; the template for the daemon's assembly layer.
- **Stanford HAI issue brief, "Designing Loyalty: AI Agents and Conflicts of Interest" (Smith, Wu, King, Aug 2026)** — [HAI](https://hai.stanford.edu/policy/designing-loyalty-ai-agents-and-conflicts-of-interest). Developers and deployers of agents should be fiduciaries with a duty of loyalty and no undisclosed conflicts, starting in finance and health. Closeness: medium-high on loyalty; policy, not verification.

## What seems genuinely new

Modest verdict: **each piece exists somewhere; the combination does not seem to.** I found nobody treating one person's AI advisor as a system that must carry an assurance case whose claims are "good for this person" and "consented to, including consent to the changes it causes in them", split into parts proved formally and parts measured per person.

Plausibly new, in rough order of confidence:

- **Consent to being changed, as a checkable property.** Carroll et al. formalize influence; Paul explains why consent to transformation is hard; Lange asks for advance notice of changes. I found no work that turns re-consent (e.g. "consent weakens with distance, re-consent more often when changing fast") into a spec you could verify or monitor.
- **Per-person evidence (N-of-1) of benefit for an AI advisor.** Existing evidence is population RCTs and benchmarks; a single-subject, pre-registered, calibrated design for one person's daemon looks unexplored.
- **"Provable telepathy": fidelity guarantees for daemon-to-daemon messages.** AI-mediated communication research measures effects; agent protocols handle transport and security; negotiation benchmarks show agents fail their principals. A formal notion of "what my daemon told yours faithfully represents me, with my consent" seems open.
- **Tulpa framing.** Tulpamancy research and AI-companion research have not, as far as I found, been joined.

What I could not verify:

- I searched the open web only; I could not read paywalled venues, and two pages (a 2026 *Minds and Machines* paper on consent and an AIES 2026 paper) were blocked to me, so near-matches may exist there.
- Industry work (e.g. internal wellbeing evals at AI labs) is mostly unpublished.
- I did not check the mental-health digital-therapeutics literature (FDA-cleared apps), which may already have assurance-style evidence for software that changes people.
- Recent preprints move fast; a check every few months is worth doing.

Why it may not have been done: the parts live in fields that rarely meet (philosophy of consent, safety engineering, HCI wellbeing studies, formal methods). Labs optimise for population-level safety, not one person's flourishing, and "good for you" is hard to specify, which is exactly the split the daemon's envelope-vs-content design addresses.

## Suggested reading order

1. **Carroll et al. 2024** — the formal heart of the consent-to-change problem; read the problem setup and the list of candidate objectives.
2. **Lange 2026, "AI Alignment and Fiduciary Obligation"** — the closest normative frame; maps directly onto loyalty/care/candour claims for the assurance case.
3. **DeepMind, "The Ethics of Advanced AI Assistants"**, chapters on value alignment, wellbeing, manipulation and multi-agent interaction — the broad map, to see what is already named.
4. **"Towards Guaranteed Safe AI"** — the world-model / spec / verifier pattern, to borrow for "prove the envelope".
5. **Vallor, *The AI Mirror*** — the strongest humanistic case for why a daemon must help you grow, not reflect you back.

## Related notes

- Project: [Provable daemon](https://www.notion.so/42b3f93ca2bc8109a11ffa06a0a56a28)
- [Thinking with AI as a mirror that changes what it shows](https://www.notion.so/42b3f93ca2bc8170a61bcd8a0d3bf28d)
- [Digitally Cloning Yourself with AI](https://www.notion.so/3c23f93ca2bc811297b0f10264e1e42b)
- Repo: [multi-agent-rules](https://github.com/reeswrites/collective-pleasure) (related formal-rules work)
