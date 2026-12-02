# Global design-system content guidance: research notes

Purpose: raw-but-organized notes for a UX-writing skill (Vietnamese real-estate product UI). Rules are paraphrased. Direct quotes are short and marked with quotation marks. Each item carries a source URL. Retrieved 2026-12-02.

Note on source availability (as of retrieval):
- Shopify Polaris "content" pages on polaris.shopify.com now redirect to shopify.dev. The full former Polaris content guidelines were read from the archived repository (Shopify/polaris-react-archive, `polaris.shopify.com/content/...`). Live successor pages: shopify.dev/docs/apps/design/content, .../content/voice-and-tone, .../user-experience/alerts.
- IBM Carbon slimmed its own writing pages and now defers grammar/punctuation/numbers to IBM Style (internal-ish). Pattern pages (forms, empty states, dialogs, notifications) and Carbon for AI still hold concrete copy rules.
- Material 3 (m3.material.io) is a JS app; read via a rendered browser.

---

## PART A. Source-by-source notes

### A1. Shopify Polaris (archived full guidelines + live shopify.dev successor)

Archive base: https://github.com/Shopify/polaris-react-archive/tree/main/polaris.shopify.com/content
Live: https://shopify.dev/docs/apps/design/content ; https://shopify.dev/docs/apps/design/content/voice-and-tone ; https://shopify.dev/docs/apps/design/user-experience/alerts

**Fundamentals** (content/fundamentals.mdx)
- Weigh every word; add content only when needed for clarity; let icons talk where possible ("+" not "+ Add").
- Design does not dictate content: a component slot for subcopy does not mean you must fill it.
- Keep it lean: shortest clearest path to the info needed to act.
- Skip punctuation except questions or text with 2+ sentences.
- Write like users talk: plain language, contractions, jargon only if it is the users' own jargon.
- Reading level: US grade 7 (fundamentals + live shopify.dev content page; tool: Hemingway).
- Inspire action: one thing to know/do next; start sentences with verbs; be direct ("add apps" not "you can add apps"); progressive disclosure for multi-part tasks.
- Live page adds: one noun/verb/phrase per concept, no synonyms for the same action (don't alternate "Upload images" vs "Add photos"); avoid idioms and irony (mistranslation); don't duplicate page title under the title bar.

**Buttons** (components/actions/button.mdx, banner.mdx, empty-state.mdx, modal.mdx)
- Clear and predictable: user should anticipate the result; never mislabel. Do "Buy shipping label" / Don't "Buy". Do "Create order" / Don't "New order".
- Action-led: start with a strong verb; {verb}+{noun} except for common actions (Save, Close, Cancel, OK). Do "Activate Apple Pay" / Don't "Try Apple Pay". Do "View shipping settings" / Don't "View your settings".
- Scannable: no articles. Do "Add menu item" / Don't "Add a menu item".
- Sentence case, no punctuation. Verbs like "View/Go/Read" often unnecessary.
- When context is already clear, verb alone is fine (Do "Save", "Edit"; Don't "Save product" when context is obvious). Tension with {verb}+{noun}: rule of thumb = add the noun only when the verb alone is ambiguous.
- Consistent labels for identical actions across objects ("Delete product", "Delete collection") (live voice-and-tone).
- Menu actions: {verb}+{noun}, verb alone if context is enough.
- Accessibility: aria-label must include the visible text (voice-control users); icon-only buttons need a label; describe the action not the icon ("Search", not "magnifying glass").

**Headings** (grammar-and-mechanics.mdx > Headings)
- Informative, descriptive, concise; single sentence; no periods/commas/semicolons; sentence case.
- Do "Online store dashboard", "Custom reports" / Don't "This is your online store dashboard", "Custom Reports", "Sell your products in person!".
- Conversational areas (home cards, empty states, sell pages) use articles and action phrasing: Do "Secure your account with two-step authentication" / Don't "Two-step authentication".

**Modal / confirmation** (components/deprecated/modal.mdx)
- Title: clear {verb}+{noun} question or statement. Do "Edit email address", "Delete customer?", "Discard unsaved changes?" / Don't "Are you sure you want to delete customer?", "Discard?".
- Body: imperative; most critical info first; Do "This can't be undone." / Don't restating the full object name plus "You cannot reverse this."
- Use "need" not "must" for requirements.
- Tertiary actions: never use to dismiss, never destructive.
- Quote user-provided names in running text: Do "Are you sure you want to delete “cat shirt”?" (curly quotes, not bold).

**Error messages** (content/error-messages.mdx)
- Explain what's wrong and what to do; be specific (exact numbers, dates, user's own data).
- Don't overapologize; don't bring "we" in unless the company caused it.
- Avoid error jargon such as "invalid".
- Prevent errors with expectation-setting content.
- Explain the behind-the-scenes cause only if helpful or if no fix exists.
- Place the error close to the problem; red = critical, needs immediate action; yellow = daily-workflow warnings.
- Anatomy: Heading (optional: state the effect, command attention) / Body (effect if no heading; how to fix; help link) / CTA (optional: one-step fix or take user to the fix location).
- Examples:
  - Multiple errors. Do "To save this product, make 2 changes:" + list "Enter title", "Add weight". Don't "There are 2 errors on this page." + "Invalid title".
  - Admin unavailable. Do heading "The page you're looking for isn't available", body "Check the web address or try again later", button "Retry". Don't "That page doesn't exist / You must have the wrong address" (blames user).
  - Banner. Do "Couldn't deposit payout" + one-sentence cause + "Update bank account" button. Don't "Invalid bank account" + long body + "Next".
  - Toast. Do "Connection timed out". Don't "Sorry, the connection time out. Try again later."
  - No solution. Do "Something went wrong. Refresh your browser to try again." Don't "Sorry, something went wrong. Learn more."
- Inline errors: since the message sits under the field, explain why; optionally offer next step or one-click fix. Phrase as an action: "Add a discount code" instead of "Discount can't be blank" (search snippet of polaris error-messages page).
- Live alerts page: lead with what happened, then path forward; no scary words, raw codes, jargon, humor, idioms. Don't "Oops, we did it again". Show inline field errors after focus leaves the field (not mid-typing). Pair color with icon.

**Toasts** (components/deprecated/toast.mdx + live alerts page)
- Short, affirmative, pattern noun + past-tense verb: Do "Product updated", "Collection added", "Connection timed out". Don't "Your product has been successfully updated", "We were unable to save the customer", "Discount: Saved successfully".
- Live alerts page: "Make toast messages three words or fewer." Use for user-initiated success; not for errors (except persistent ones like connection loss).
- Toast action: only if the same action exists elsewhere on the page; label preferably 1 verb (Undo, Retry, View, Edit); never "OK", "Got it", "Dismiss", "Cancel" (X already dismisses).
- Toast with action: persist at least 10,000 ms (accessibility).
- Toasts are aria-live assertive; don't put critical info in them.

**Banners** (feedback-indicators/banner.mdx + live alerts)
- One theme; 1-2 sentences body; max one primary action; not for marketing.
- Do: state the limit (20 themes) and the fix (delete unused themes) in two short sentences. Don't: restate the heading, then repeat the limit and fix in a longer body.
- Success banner only when feedback is delayed/persistent or has a CTA; don't use success banner for something the user just did (use toast).
- Dismissed banners should not reappear in the same session.

**Empty states** (layout-and-structure/empty-state.mdx)
- Title action-oriented: Do "Create orders and send invoices" / Don't "Orders and invoices".
- Subtitle conversational (articles allowed), explains the title.
- Primary action {verb}+{noun}; secondary action e.g., "Learn more".
- Illustration is decorative: alt="".

**Text fields / labels / placeholders / help text** (patterns-legacy/text-fields.mdx; components/selection-and-input/text-field.mdx)
- Labels short, noun form ("Name"). Standalone field outside a form can use a CTA label ("Leave a comment").
- Avoid placeholder text in general: low contrast, inconsistent AT support, disappears on typing (cognitive load), limited space. Exception: search fields.
- Never put information required to use the field in the placeholder; label carries critical instructions; help text carries extra guidance.
- Help text: use when the label isn't enough, to give guidance, or show a required format. Don't repeat the label. If room for only one, give the example.
- Modeled inputs (dates, tags): always give an example; introduce with "Example:" not "e.g.".
- Free-text inputs: no example (don't presume content).
- Multiline: help text says how text is used and who can see it.

**Tooltips** (overlays/tooltip.mdx)
- Sentence case, concise; never for error messages or important account information (Don't put a payment demand in a tooltip).

**Loading** (patterns-legacy/loading.mdx)
- Feedback within 100 ms; progress at <=1 s intervals feels continuous; >10 s risks abandonment, so set expectations and let the user decide to wait.
- Prefer skeletons that match the final layout; show real content and active controls; avoid empty views with only a spinner.

**Alt text** (content/alternative-text.mdx)
- Short, specific, contextual; plain text; screen-reader listening is about 3x slower than visual reading.
- Drop articles, "image of"/"photo of"; no emoji or "!!"; spell acronyms with spaces if they should be read as letters.
- Same image, different alt depending on purpose (decorative hero: alt=""; product listing: model and color).
- Decorative (empty-state illustrations, dividers), images with adequate captions, progress bars that duplicate text: alt="".
- Interactive icons: describe the action, not the picture. Vague CTAs ("Learn more") get an accessible label naming the destination.
- Set the page lang attribute (and lang on foreign phrases) so pronunciation/translation tools work. Highly relevant for Vietnamese pages with English terms.

**Grammar and mechanics** (content/grammar-and-mechanics.mdx)
- Sentence case for headings, buttons, card titles, email subjects.
- Contractions yes.
- Bold sparingly; never bold user input or object names in confirmations (use quotes).
- Links: avoid if possible; never "click here"/"here"; max one "Learn more" per screen; punctuation outside the link.
- Lists: introduce with full sentence + colon; capitalize each item; if any item has 2+ sentences punctuate all; no trailing commas/semicolons.
- Numbers: numerals always ("5 orders"); commas for 4+ digits; avoid "12 k"; en dash for ranges, no spaces ("5–10 products"); open ranges "and up"/"or more" not "+" or ">"; downward ranges spelled exactly.
- Dates: full month name or 3-letter abbreviation; never numerals only (12/11/24 is ambiguous); no ordinals (23rd).
- Time: date and time joined with "at"; timestamp ladder: <1 min "Just now"; 1-60 min "13 minutes ago"; today "10:30 am"; yesterday "Yesterday at 10:30 am"; last 7 days "Friday at 10:30 am"; 7 days-1 year "Aug 14 at 10:30 am"; >1 year "Aug 14, 2016".
- Units: space between number and unit ("2 kg"); don't pluralize units; unit once at the end of a series; no space around slash in price-per-unit ("$100/m"); decimals not fractions; metric outside US/Liberia/Myanmar; m² for area.
- Currency: amount then currency code ("$10,000 USD").
- Pronouns: user = "you"; never "my" in UI ("your Profile" not "My Profile"), except consent statements where the user speaks ("I agree to the terms"). Company as "we" only when a human acts.
- Ampersands: don't ("Zones and rates").
- Colons: avoid in sentences; don't use to introduce radio/checkbox groups; do use before bulleted lists.
- Ellipsis: avoid; not in placeholders, not to trail off; only for truncation; use the single … character.
- Em dash: only if splitting into two sentences can't make it clearer; en dash for ranges.
- Exclamation: avoid; at most one per page and only for genuinely big moments (Do "You've launched your first online store!" Don't "You've updated your product title!").
- Periods: none in single-sentence interface copy; OK with 2+ sentences; none in lists of links.
- Question marks: avoid; OK when the answer is unknown ("Forgot password?"); not for the only option or on/off toggles ("Show quantity box").
- Quotation marks: curly; to mark user input in running text.
- Truncation: think about which part matters (often truncate the middle).

**Voice and tone (live shopify.dev)**
- Structure: Voice (constant) = 4 attributes in "X, not Y" pairs: Real not tough/overly familiar; Proactive not pushy; Dynamic not scattered; Guiding not handholding.
- Tone (varies) across 8 contexts, each with Do/Don't: everyday tasks; learning; simple errors; acknowledging effort/completion; motivating action; serious problems; announcing new features; celebrations.
- Tone is chosen by situation, not by guessing emotions.
- Rules: avoid filler and trailing ellipses; simple errors explain the fix, no alarming terms or raw codes; serious problems state business impact plainly, next steps, apologize only when at fault; don't call routine steps "successes"; announcements dismissible/postponable; celebrate only major milestones and don't take credit for the user's achievement.

### A2. Atlassian Design System

Index: https://atlassian.design/foundations/content (5 pages: inclusive language; style, grammar and punctuation; voice and tone; date and time; designing messages).

**Voice and tone** https://atlassian.design/foundations/content/voice-tone
- 3 voice traits: Bold; Optimistic; Practical, with a wink.
- 6 voice principles mapped to the user journey: Inform (build trust) -> Empower (inspire action) -> Encourage -> Motivate -> Satisfy -> Delight.
- Tone-by-context table (context / likely feeling / tone): new users & trials (confusion) -> less bold, more prescriptive; power users (confidence) -> bolder; deadlines/blocking errors (stress) -> practical, direct; errors & warnings (frustration, fear) -> clear, calm, supportive; success (pride, relief) -> practical with light wink; education (curiosity) -> expert, motivating.
- Humor only when the user succeeds or is relieved, never when stuck; humor may not translate.

**Designing messages** https://atlassian.design/foundations/content/designing-messages
- Message types: information, error, success, warning, feature discovery, empty state. Each maps to components (banner = critical system-level only; flag = event-driven toast-like; section message = above affected area; inline message; modal; spotlight).
- Color+icon per type (info blue "i", success green check, warning yellow triangle, error red diamond, discovery purple).

**Error messages** .../designing-messages/error-messages
- Error = problem that already happened after the user acted. Must say: what happened, consequences, what to do. Optional: why, whether it will recur.
- Title optional; informative, makes sense alone; don't put the instruction in the title; 3-4 words excluding articles; sentence case.
- Body 1-2 sentences; reason, problem, what to do, what happens if not; don't repeat title; if cause unknown don't invent one.
- First sentence = most likely cause or simplest fix; second = fallback (contact support).
- Dead ends: start short and kind; add context only if the error recurs.
- CTA: imperative verb describing outcome ("Save", "Remove", "Create"), not "OK"; 1-2 words; always offer dismiss/cancel.
- Avoid "please" (implies optional) and "sorry" (inflates severity); use niceties only for severe, irreparable consequences.
- Pronouns: avoid "we" when describing the problem (page's claim: it can make people feel responsible), use "you". NOTE contradiction: the warning-messages page recommends "we're" rather than "you're" to avoid blame (Do "We're running into some difficulties." Don't "You've lost connection."). Resolution for a skill: never make the user the grammatical cause of a system failure; name the system/object as subject ("Connection lost" / "Couldn't save").

**Warning messages** .../designing-messages/warning-messages
- Warning = before the action; may or may not require action.
- Title 3-4 words; Do "Your bill may increase." Don't "Time to pay up!" (wink is risky).
- Patterns: raise awareness (dismiss button); imminent problem (each option its own button; give timeline; no panic); confirm a risky action (ask, explain why they might not, commit + cancel buttons, say whether it can be undone).
- Don't threaten: Do "Payment details needed." Don't "We're going to close your account."

**Success messages** .../designing-messages/success-messages
- Avoid "Success!" and "successfully" in titles; no exclamation marks; 3-4 word titles, sentence case, no period.
- Body: confirm what was done; give a way to view created item; say what's next, and how to undo.
- CTA only when there's a follow-up; 1-2 words; always dismissible.
- Frequent messages = shorter and less playful; vary wording if repeated. Celebration should be proportionate: the page's metaphor is flowers, not puppies, for low-commitment moments.

**Empty state** .../designing-messages/empty-state
- Two kinds: empty state (task finished or data cleared, e.g., cleared inbox) and blank slate (never used the feature).
- Title short, scannable; can describe the state or say what to do; no punctuation unless question.
- Body 1-2 sentences: why it's empty and where to go next; celebrate if there's nothing to do.
- CTA imperative, 1-2 words, complements title; limit CTAs; give a way to dismiss.

**Modal dialog** https://atlassian.design/components/modal-dialog/usage
- Every modal needs a visible title (h1). One task per modal; everything needed is inside.
- Primary button reflects the title (title "Fork <repo>" -> button "Fork repository").
- Buttons right-aligned, primary to the right of secondary. No dialogs that open dialogs.

**Style, grammar and punctuation** https://atlassian.design/foundations/content/language-and-grammar
- Page structure: Style and formatting / Grammar / Punctuation; each rule with Do and Don't.
- Sentence case for titles, headings, menu items, labels, buttons (Do "Create work item").
- Headings: no periods; avoid question marks (rephrase as statement); start UI headings with an action verb; avoid gerunds in UI copy; articles omitted except conversational spots (empty states, marketing).
- Buttons/labels: no articles (Do "Create password").
- Periods: end full sentences incl. helper text, messages, notifications; none on headers, titles, tooltips, field descriptions, menu names. (Differs from Polaris/M3 which drop periods on single sentences.)
- Exclamation: avoid in UI; marketing max one per page.
- Ellipsis: single character.
- Em dash: sparingly; prefer rewriting/splitting.
- Ranges: use "to" instead of a dash (screen readers read hyphens), except tight spaces.
- Lists: 6 items or fewer.
- No "e.g.", "i.e.", "etc.", "&" (localization and AT). Don't use ">" for UI paths; say "then".
- Numbers: digits; "Step 1 of 2" (use "of", not slash); commas from 1,000.
- Tense: present for instructions/messages; past for completed actions in error headings and success flags ("Upload failed").
- Truncation: avoid; shorten or wrap; test at multiple widths/zoom; if unavoidable, full text in a tooltip.

**Date and time** https://atlassian.design/foundations/content/date-time
- Relative for near events, absolute beyond about 1 week; always expose the exact timestamp (tooltip).
- Ladder: "just now" -> "X minutes ago" -> "X hours ago" -> "yesterday" -> "X days ago" (2-6) -> "1 week ago" -> full date. Future: "shortly", "In X minutes", "tomorrow", "In X days".
- Never hardcode or hand-localize dates; designers specify the length (full/long/medium/short), the i18n library formats. Numeric short dates only for storage/sorting.
- Avoid "fortnightly", "bi-" prefixes ("every 2 weeks").

### A3. IBM Carbon

**Content overview** https://carbondesignsystem.com/guidelines/content/overview/ (and /writing-style/)
- Sentence case for headings, titles, labels, banners. Use standardized terminology; check whether a term exists before coining one. Detailed grammar/punctuation/numbers deferred to IBM Style.

**Forms** https://carbondesignsystem.com/patterns/forms-pattern/
- Labels: 1-3 words; sentence case; no colon; state the input ("Postal code" not "Enter your location"); every input has a label.
- Helper text: need-to-know info, persists while typing; not longer than the input; never instead of a label.
- Placeholder: only hints/format examples; never crucial info (disappears); never as label; anonymized examples; complex requirements (password rules) go in helper text or tooltip.
- Errors: what went wrong + how to fix; specific (example on page: password must be at least 16 characters); validate on blur, inline; server errors as inline notification plus field messages; clear the error once fixed.
- Required/optional: mark the minority ("(optional)" if most are required, "(required)" if most are optional); be consistent product-wide.

**Empty states** https://carbondesignsystem.com/patterns/empty-states-pattern/
- 3 types: no data (first use), user action (no search results, task completed), error management (permissions, system problem, config needed).
- Title: short, positive. Do "Start by adding data assets" / Don't "You don't have any data assets".
- Body: next step; optionally why empty and the benefit. Primary action: button, inline link, or pointer to the UI control. Secondary: docs link. Image optional, skip in small spaces.
- Don't: competing options, product jargon, unrelated content, dead ends; no jokes in error empty states.

**Dialogs** https://carbondesignsystem.com/patterns/dialog-pattern/
- Confirmation: name the action, explain consequences; title and primary button both reflect the action; destructive/irreversible = danger modal.
- Title brief and describes the task. Body only what's needed; no links that pull users away; too big -> full page.
- Buttons: specific verbs (Add, Delete, Save); avoid "Done", "OK"; one primary action; in multi-step modals the last "Next" becomes the final action's name.
- Validation in dialog: keep open, inline error.

**Notifications** https://carbondesignsystem.com/patterns/notification-pattern/
- Task-generated notifications need less context; system-generated (out of context) need more.
- Inline: under two lines; persists until dismissed or resolved.
- Toast: max 3 lines; actionless toasts may auto-dismiss; toasts with actions persist.
- Actionable: one action, label 2 words or fewer.
- Callout: guidance before a task; not for success/error; not dismissible.
- Banner: product/system-wide, one at a time.
- Never auto-dismiss critical messages; allow users to reduce noncritical notifications (WCAG 2.2.3/2.2.4).

**Carbon for AI** https://carbondesignsystem.com/guidelines/carbon-for-ai/ ; AI label https://carbondesignsystem.com/components/ai-label/usage/
- Mark AI-generated content with an AI label; label opens an explainability popover (first layer; deeper detail on demand). Recommended popover template sections: Overview, Supporting details, Artifacts and resources, Additional actions.
- Show AI presence at every level (word -> page). Focused label (per instance) vs broad label (section summary) vs both.
- If the user edits AI content, AI styling is removed and a "revert to AI" control appears.
- Don't use AI styling decoratively; don't use the label as a trigger for "regenerate"; don't disable it.
- "AI" abbreviation is localizable (e.g., IA, KI). For Vietnamese: "AI" is widely understood; Vietnamese equivalent is "trí tuệ nhân tạo" (TTNT) but "AI" is common in product UI.

### A4. Google Material 3

**Content design overview** https://m3.material.io/foundations/content-design/overview : UI text should be clear to anyone; follow AP style unless noted.

**UX writing best practices** https://m3.material.io/foundations/content-design/style-guide/ux-writing-best-practices
- Explain consequences in neutral, direct language; no alarming/intimidating/condescending cautions. Do: tell users what happens and how to undo. Don't: misrepresent consequences or steer the decision.
- Scannable: specific titles/headings that describe the topic; headings and subheads group info.
- Sentence case for all text incl. titles, labels, menu items, nav, app bars, buttons.
- Abbreviations sparingly; no "e.g."/"etc." -> "for example", "and more".

**Word choice** https://m3.material.io/foundations/content-design/style-guide/word-choice
- Use "you/your". Don't mix "me/my" with "you/your" on the same screen. Caution with "I"/"we" for a company voice. Exception: legal/consent first person ("I agree to the terms of service").

**Grammar and punctuation** https://m3.material.io/foundations/content-design/style-guide/grammar-and-punctuation
- No periods on single sentences in labels, tooltips, bulleted lists, dialog body text, hyperlinked text; periods for multiple sentences.
- Contractions yes; "do not" OK when extra emphasis/caution is needed.
- Serial comma. Commas for 1,000-1 million; abbreviate "M" when conveying volume.
- No colons in headings.
- Exclamation: sparingly, only greetings/celebration; Don't in empty states and common tasks.
- Ellipsis: to show action in progress ("Loading…") or truncated text; no space before; NOT on menu items/buttons that open a dialog. (Differs from older Microsoft/Apple convention of "Save as…".)
- Parentheses only to define terms, not for side thoughts.
- Ampersand allowed in tight headers/nav/buttons; spell "and" in sentences.
- Em dash best avoided in UX writing; en dash no spaces for ranges.
- No all-caps blocks (not accessible).

**Global writing** https://m3.material.io/foundations/content-design/global-writing/word-choice
- "Other languages average at 1.5 times longer than English" (budget ~50% expansion).
- Explain local references in translator message descriptions (locations, names, currencies, temperatures, date formats, providers).
- Avoid abbreviations; clarify pronouns ("it") and "this/that" (repeat the noun) because translators see isolated strings and many languages gender nouns.
- Avoid idioms and polite expressions ("Please", "Sorry", "Thank you"), especially in error messages; "please" OK when asking for something inconvenient.
- Words with noun/verb ambiguity ("filter", "change") need context.

**Notifications (push)** https://m3.material.io/foundations/content-design/notifications
- About the user, not the product; front-load; CTA concise and specific; avoid dynamic text in titles (breaks limits when translated; if needed pair with max one more word; have a fallback string).
- Character limits: Title <29 chars; collapsed body <40; expanded body <80; 1-2 buttons of 1-2 words.
- SMS: <160 chars Latin, <134 non-Latin. (Vietnamese with diacritics in GSM-7 is not supported: Unicode SMS drops to 70 chars per segment; check carrier. This is an inference, not from M3.)
- Emoji sparingly; never to accentuate bad news; no jokes in notifications.
- Use day-of-week instead of "today/tomorrow" (about 20% read notifications on a later day).
- Don't repeat the app name; give in-context opt-out with stated benefit.

**Snackbar** https://m3.material.io/components/snackbar/guidelines
- One at a time; single action (e.g., "Undo"); dismiss action unnecessary.
- Text: one line when possible; up to two lines on mobile; no icons, no inline links; ideal line length 40-60 chars on wide screens.
- Auto-dismiss 4-10 s; on web, pair with inline feedback (e.g., "Save" button becomes "Saved") or make it actionable (persists).

**Dialogs** https://m3.material.io/components/dialogs/guidelines
- Headline: brief, clear statement or question; avoid apologies ("Sorry for the interruption"), alarm ("Warning!"), ambiguity ("Are you sure?").
- Max two actions: one confirming + one dismissive; single action only for acknowledgement. No "Learn more" third action.
- Confirming action names the outcome ("Send", "Create"); avoid "Done", "OK", "Close".
- Field errors inline; general errors (network) in a basic dialog when confirm fails.
- Long/variable (translated) headlines in full-screen dialogs go in the content area, not the app bar.

### A5. Microsoft (Writing Style Guide + Windows/Fluent UX guidance)

**Top 10 tips** https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice
- Bigger ideas, fewer words (Do "Ready to buy? Contact us."). Write like you speak; read aloud. Example rewrite: replace "Invalid ID" with telling the user what a correct ID looks like.
- Contractions for friendliness. Get to the point fast; front-load keywords. Be brief.
- When in doubt, don't capitalize: sentence case.
- No period or colon at the end of titles, headings, UI titles.
- Serial comma. One space after periods. Closed em dash in Microsoft style (it allows em dashes; others discourage them in UI).
- Start statements with a verb; cut "you can"; avoid "there is/are".

**Windows app writing style** https://learn.microsoft.com/en-us/windows/apps/design/style/writing-style
- Voice principles (Fluent): warm and relaxed; ready to lend a hand; crisp and clear.
- Lead with what's important (Do "Select filters to add effects to your image." Don't open with a long "If you want to..." clause).
- Active voice (Do "Restart the app to see your changes." Don't "The changes will be applied when the app is restarted.").
- Address user as "you"; app's perspective as "we"; never "I/me" for the app.
- Abbreviations: define on first use; avoid if localizing or for ESL users.
- Periods: full sentences in tooltips, error messages, dialogs; none on buttons, radio buttons, labels, checkboxes.
- Errors: never blame the user; say what went wrong, what happens next, and a realistic fix; drop extraneous info. Do "We couldn't upload the picture. If this happens again, try restarting the app." vs a long "An error occurred..." version.
- Dialogs: "call and response" between title and buttons; buttons must answer the title's question.
- Buttons: at most "a couple short words"; active verbs ("Install now", "Share").

**Win32 error message guidelines** https://learn.microsoft.com/en-us/windows/win32/debug/error-message-guidelines
- A good error says: what happened and why; end result for the user; how to prevent recurrence.
- Separate message per known cause (no one generic message for everything).
- No jargon, slang, abbreviations; avoid uppercase and exclamation points; don't make the user feel at fault; don't anthropomorphize; avoid "bad" (say what criteria to meet); avoid "please" (implies a required action is optional).
- Present tense for current conditions; past tense for a distinct past event; passive acceptable to describe the error condition.
- Legacy button rules (Yes/No only after a question; Close vs Cancel semantics). Modern systems (M3, Intuit, NN/g, Carbon) supersede this with specific verbs.

**Global communications / writing tips** https://learn.microsoft.com/en-us/style-guide/global-communications/writing-tips
- Short simple sentences; replace complex paragraphs with lists/tables.
- Keep "that", "who", and articles (help translators/MT parse).
- Include verbs in short headings/labels if needed for clarity ("Access is denied" rather than "Access denied").
- Avoid idioms, culture-specific references, modifier stacks; keep modifiers near the word ("only").
- Don't chain more than three clauses with and/or/but (better: two).
- One word per concept; never one word for two concepts.
- Limit fragments; be careful with -ing and -ed words (ambiguous role).

**Accessibility: writing for all abilities** https://learn.microsoft.com/en-us/style-guide/accessibility/writing-all-abilities
- Lead with what matters; short paragraphs; aim for one verb per sentence; read text as a screen reader would.
- Parallel structures for similar items.
- Spell out "and", "plus", "about" instead of symbols (+, ~, &), which screen readers misread.
- Link text must make sense out of context; distinguish links visually by more than color.
- No forced line breaks inside sentences.
- Don't use directional words (left, right, above, below) as the only location cue.
- Input-neutral verbs ("select" not "click"/"swipe").

**Bias-free communication** https://learn.microsoft.com/en-us/style-guide/bias-free-communication
- Gender-neutral terms (chair not chairman; workforce not manpower; salesperson/sales representative).
- No generic he/she: rewrite with "you", plural, "the", role names; singular "they" as fallback; never "he/she" or "s/he".
- Diverse names and roles in examples; avoid Western/affluent-only scenarios; avoid politically disputed places in examples.
- No generalizations about cultures; no slang that appropriates; avoid militaristic or racially loaded terms (primary/subordinate not master/slave).
- People-first disability language; no pity words ("suffering from").
- Vietnamese adaptation note (inference): avoid gendered default forms of address in UI (anh/chị); prefer "bạn" or role nouns ("người mua", "chủ nhà", "môi giới"), and avoid stereotypes in example personas (e.g., gendered roles for buyers/agents).

**Fluent 2 Responsible AI** https://fluent2.microsoft.design/responsible-AI/  (see A11)

### A6. GOV.UK Design System and content design

**Error message component** https://design-system.service.gov.uk/components/error-message/
- Only for validation errors the user can fix. Ineligibility, permissions, capacity or system faults go on dedicated pages ("There is a problem with the service", "Page not found", "Service unavailable").
- Say what happened and how to fix it; plain, positive, direct; reads naturally aloud; no jargon, no blame, no humor.
- Banned/avoided words: "please", "sorry", "valid", "invalid", "forbidden", "illegal", "prohibited", "you forgot".
- Avoid generic messages ("An error occurred", "This field is required", "Select an option").
- Different message per error type; instructions for empty fields, descriptions for rule breaches.
- Reuse the field label's wording; identical text in the field message and the error summary.
- Templates (examples on page):
  - Empty: "Enter your first name"
  - Too long: "Name must be 35 characters or less"
  - Wrong format: "Enter a National Insurance number in the correct format"
  - Date must be past: "The date your passport was issued must be in the past"
  - Date range: "Enter a date after 31 August 2017 for when you started the course"
  - Choice: "Select if you are British, Irish or a citizen of a different country"
- Placement: after label and hint, before the input; red border on field; never clear user input.
- Visually hidden "Error:" prefix for screen readers, localized in other languages (Welsh "Gwall:"). Vietnamese equivalent: "Lỗi:".
- Error summary at the top listing all errors, linking to fields. Track error frequency to improve content.

**Text input** https://design-system.service.gov.uk/components/text-input/
- Visible label above input; short; sentence case; no colon. One-question pages can make the label the h1.
- Hint text: one short sentence, no full stop; no links inside hints (screen readers don't announce them as links); no long explanations (read on every focus).
- Never use placeholder as label, hint, or example.
- Size input width to expected content (e.g., postcode 10 chars) as a visual hint.
- Prefix/suffix for units (£, kg) but also state in label ("Cost, in pounds"); accept input that includes the symbol.
- Set autocomplete attributes (WCAG 1.3.5); turn spellcheck off for names, emails, reference numbers.

**Notification banner** https://design-system.service.gov.uk/components/notification-banner/
- Types: Important (neutral) vs Success (only to confirm something the user expected). Heading "Important"/"Success" so meaning doesn't depend on color.
- One banner per page; use sparingly; never for validation errors; in linear journeys use a confirmation page instead.
- Success example heading names the outcome ("Training outcome recorded and trainee withdrawn").

**Confirmation pages** https://design-system.service.gov.uk/patterns/confirmation-pages/
- Panel with outcome + reference number; then "What happens next" with timing; contact details; link to save a record; feedback link. No interactive elements inside the panel.

**Writing for user interfaces (Service Manual)** https://www.gov.uk/service-manual/design/writing-for-user-interfaces
- Use users' own words; specialists also prefer plain language.
- Start with fewer words; add help text only when research shows a need; if you must explain the interface, fix the interface.
- One idea per sentence; front-load keywords: "Total cost" not "This is the total cost"; "Wrong password" not "You have entered the wrong password".
- Avoid "now" ("Apply" not "Apply now") unless there is a choice.
- "Sorry" only for serious failures (service down), never in validation errors; "please" usually omitted; "thank you" usually omitted ("Application complete" not "Thank you for your application").
- No humor in errors. Aim to be unremarkable.
- Don't rely on shape/color/position ("click the green button"); link text must stand alone; when shortening repeated links ("Change"), add visually hidden text.
- "You/your" when the service speaks; "I/me/my" when the user speaks (consent, choices). Singular "they".
- Simple contractions OK; avoid negative contractions (can't, don't) and should've-type forms.

**Style guide A to Z** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/
- Numerals for most numbers; ranges with "to" ("500 to 900"); dates "14 March 2025" (no ordinals, no comma); "midday"/"midnight" not 12:00; "9am to 5pm".
- Money: no decimals unless pence ("£75"); "£200,000" not "£0.2 million".
- "%" with numbers. No "&". Spell out acronyms on first use.
- No block capitals. "Select" not "click". Specific, front-loaded link text.
- Replace "eg/ie/etc" ("for example", "such as"); screen readers may read "eg" as a word.
- Bold only for interface element names in instructions; no italics.

**Clear language** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/
- Split sentences over 25 words; paragraphs max 5 sentences.
- Plain swaps: purchase->buy, assist->help, approximately->about; "-ion/-ment" nouns lengthen sentences.
- Modal verbs: "must" = legal requirement; "need" = required step without penalty; "can" = optional (avoid "may be able to").
- Explain specialist terms on first use.

### A7. Intuit Content Design  https://contentdesign.intuit.com/

Site structure (useful model): Foundations (basics, content strategy, testing, emotional design, "writing small") / Voice & tone (voice, tone) / Style & usage (principles, emoji, formatting, numbers, punctuation, product names) / Talking to customers (bad news, celebrations, consent and permission, emails, experts, help, money terms, security and data) / Product & UI (actions, confirmations, empty states, errors, fields, mobile, notifications, tooltips, writing about UI) / Accessibility & inclusion (accessible content, alt text, readability, inclusive content, anti-racist language) / AI (foundations, voice & tone, using AI, UX patterns, writing about AI, AI word list) / Word list (A-Z) / Content patterns.

**Actions (buttons/links)** https://contentdesign.intuit.com/product-and-ui/actions/
- Verb + noun; specific about what happens next; avoid "Next"/"Continue" when a specific verb fits (multi-step flows excepted); "Get started" only if the next page needs action.
- Never "click here", "here", "learn more", "click" as link text.
- Length: buttons 2 words ideal, 3 OK, 4 rare, always under 24 characters (non-English exceptions may apply). Links: at least 8 characters, max 6-8 words (about 55 characters).
- Sentence case, no all caps (except "OK"), no emoji, no punctuation, no bold/italic/underline.
- Never mislead; no confirmshaming (Don't "I don't want to save money").
- Rewrites: "Schedule a phone consultation" -> "Schedule a call"; "Tell us what you think" -> "Give feedback"; long report name -> "Run report".

**Confirmations** https://contentdesign.intuit.com/product-and-ui/confirmations/
- Use a confirmation dialog only for hard-to-undo, data-losing, unexpected-effect or teammate-affecting actions; skip it when undo is easy. Overuse leads to click-through.
- Title: a question requiring a response; starts with the same verb as the option chosen (chose Delete, don't write Remove); specific (name item/count); avoid "Are you sure...?", "Do you want to...?", "Warning".
- Body: consequences (undoable? what's lost? what else is affected?); omit if it only repeats the title; passive OK to soften.
- Buttons: two options; labels restate the action; no Yes/No/OK; don't pair "Cancel" with Delete/Undo/Remove (confusing). Example: "Save changes?" -> "Don't save" / "Save".
- Destructive: same verb in title and confirm button; body states what is lost.
- Success toasts: noun + past-tense verb, few words, one action max (Undo); no punctuation, no articles, neutral, no exclamation, no "successfully", no links. Do "Link copied", "Tag deleted". Don't "Invoice sent successfully!".

**Errors** https://contentdesign.intuit.com/product-and-ui/errors/
- Structure: headline (one line), optional supporting info, CTA. If the fix is simple and certain, put the CTA in the headline.
- Tone by severity: minor (wrong password, offline) casual; moderate (permissions, sync wait) neutral + one-click fix; severe (data loss, payment failure) neutral, de-escalating; don't speculate on fraud.
- Never blame; say when the company caused it; "sorry" sparingly; no humor; avoid "oops", "whoops", "hmm", "yikes".
- Avoid: error, wrong, invalid, fail/failure, declined, denied, forbidden, fraud, restricted, suspended, prohibited.
- Never show error codes to users (log them).
- Prefer field-level over vague page-level errors.
- Offer one-click fix or support path; "try again" rather than dead end, but prefer specific actions; be specific about timing when known.
- Explain cause only if needed, at grade 5-8 reading level.
- Examples: Do "Try reducing this file to 30 MB or less." Don't "Your file's too big." Do "Sign in to continue." Don't "You have not been logged in." Do "Your account is connected, but your forms aren't ready yet." Don't "Forms not ready (902)." Field-level "Address not found" vs page-level vague "Please make sure your address information is correct."

**Empty states** https://contentdesign.intuit.com/product-and-ui/empty-states/
- 3 types: first-time use; no info/data (deleted, or search/filter returned nothing); task completion (celebrate).
- Headline required (gist in one line); body optional, doesn't repeat headline; up to 2 CTAs (primary + secondary).
- Positive, never shame; delight only for celebratory moments; recurring empty states favor brevity.
- Don'ts: bare placeholder "No message"; "Oops! There's nothing here yet."; "Hmm..."; flat "No vendors yet." Do: say what will appear and when; suggest a different search or browsing; explain the benefit ("add vendors to see what you pay them").

**Fields** https://contentdesign.intuit.com/product-and-ui/fields/
- Labels outside the field; short; no all caps; formatting cue (e.g., date pattern) in the label or persistent text under the field.
- Placeholder is off by default; never replaces or repeats the label; never the only place for formatting.
- Show all fields at once when fewer than 6 inputs.
- Required/optional: if most are required, say so once at the top and mark "(optional)"; if most are optional, explain the marker and use an asterisk (or "(required)" if asterisks are used for footnotes); never signal required-ness only via placeholder/tooltip; use the HTML required attribute.
- Inline validation after tabbing out or on save; keep entered data; long forms get a page-level list.
- Command-oriented, specific, no "hmm"/"please"; end full-sentence messages with a period.
- Do "Enter a phone number." Don't "Too many characters." Do "Enter a five-digit ZIP code." Don't "Enter a complete ZIP code." Do "Use numbers only." Don't "Please use numbers only."

**Notifications** https://contentdesign.intuit.com/product-and-ui/notifications/
- Lead with key info/benefit; specific CTA; tone by urgency (low/medium/high); warmer for milestones, functional for alerts.
- Send as few as possible; bundle; avoid night/early morning in user's time zone; no sensitive info in push; emoji sparingly.
- Do state specifics (dates, amounts, next step). Don't use teasers, guilt, hype, or over-apology.

**AI UX patterns** https://contentdesign.intuit.com/ai/ux-patterns/ and **Writing about AI** https://contentdesign.intuit.com/ai/writing-about-ai/  (see A11)

### A8. Mailchimp Content Style Guide  https://styleguide.mailchimp.com/

**Voice and tone** https://styleguide.mailchimp.com/voice-and-tone/
- Voice = constant; tone = adapts to reader's emotional state; clarity beats entertainment. Traits phrased as balanced pairs (e.g., educate without patronizing; subtle over noisy; wry over farcical; plainspoken; genuine; translator; dry humor).
- Humor only if natural; "if unsure, keep a straight face". Active voice; plain English; positive language.

**Grammar and mechanics** https://styleguide.mailchimp.com/grammar-and-mechanics/
- Exclamation points: sparingly, never more than one, never in failure messages or alerts.
- Ellipses: avoid for emphasis; not in titles/headers.
- Numbers: numerals (except sentence start); commas over 3 digits; % symbol; dates spelled out (abbreviate only when tight); times with space before am/pm, omit ":00".
- Ampersand only in brand names. Singular "they"; no "one" as pronoun.

**Writing for translation** https://styleguide.mailchimp.com/writing-for-translation/
- Active voice; subject-verb-object; simple sentences; positive phrasing (negative questions misread).
- Clarity over brevity: keep "that", articles, repeated subjects/verbs.
- Repeat nouns instead of vague "this"/"it".
- Avoid -ing forms, idioms, slang, clichés, shortened words, Latin abbreviations, noun-to-verb conversions, double negatives, synonyms for one concept.
- Ambiguous words: "once" (use "after/when"), "since" (use "because"), "right" (correct vs direction).
- Currency with 3-letter code ("25 USD") for global audiences; metric.
- Informal tone may offend in some cultures; ask translators; offer formal and informal versions where the language allows. (Vietnamese has strong formality registers; decide one form of address up front.)

**Writing for accessibility** https://styleguide.mailchimp.com/writing-for-accessibility/
- Link text describes action/destination; no "click here"/"learn more".
- Alt text on every image, tailored to purpose; charts get their data.
- One H1; consecutive heading levels; real lists, not line breaks.
- No directional language ("right sidebar") because layouts change on mobile.

### A9. Salesforce Lightning Design System (SLDS 1 archived guidelines; SLDS 2 site is JS and content pages redirect)

**Messaging overview** http://spring-21.lightningdesignsystem.com/guidelines/messaging/overview/
- Principles in "X, not Y" form: Timely, not noisy; Informative, not verbose; Actionable, not static; Cross-device, not duplicative.
- Decision method: (1) pick messaging TYPE from the user interaction (system / engagement / access / feedback), (2) pick COMPONENT with the right prominence (inline text, popover, notification, toast, alert, illustration + inline text, modal, prompt), (3) pick STATE (empty, error, informational, offline, success, transient, warning). Worked example: user saves a record -> type feedback -> component toast -> state success -> success toast.
- Icon semantics per state (error, info, offline, success, warning, user, wrench = maintenance).

**Messaging states** http://spring-21.lightningdesignsystem.com/guidelines/messaging/states/
- Written as If... Then... rules. Highlights:
  - Empty component -> inline text in the component; empty page -> illustration + inline text.
  - Form field errors -> inline text per field + popover summary ("Review the following fields: ...").
  - Action failed for system reasons -> error toast (should be rare).
  - Card content can't load -> inline error text in the card.
  - Session-wide system error / offline / admin status -> alert (persistent).
  - Random system error -> prompt (rare).
  - Inaccessible page (not found, no permission) -> illustration + inline text page.
  - Long process errors/success (imports) -> notification.
  - Success after manual action -> success toast; after automatic action (autosave) -> inline text (frequent, least obtrusive).
  - Partial success with extra info (added 80 of 100; 20 already existed) -> informational toast with title + description.
  - Transient (saving, loading) -> inline text, removed when done; uploads -> modal with progress bar.
  - Destructive/major-impact/abandoning action -> modal confirmation.

**Voice and tone** http://spring-21.lightningdesignsystem.com/guidelines/voice-and-tone/
- Custom apps should "sound like" the platform; same guidelines for UI text, errors, help, docs. Details live in a downloadable voice guide and the Salesforce style guide.

**Bot personality / conversation design** https://lightningdesignsystem.com/guidelines/conversation-design/bot-personality
- Confirmations: confident, not overly casual or enthusiastic. Apologies: convey regret without over-apologizing, keep the conversation moving.
- Tone shifts by journey moment: celebratory after task completion, encouraging for new features, constructive when solving issues.
- Don't assign gender to bots. Brand voice values listed: honest, clear, inclusive.

**AI trust patterns** https://salesforce.com/news/stories/ai-trust-patterns
- "Mindful friction": deliberate review points before AI output is saved/sent (e.g., generated email requires confirmation).
- Sparkles icon marks generative AI use; check marks show when an AI process finishes.
- Users can edit AI output; citations show sources; feedback via edits, comments, thumbs.
- Send/submit buttons share visual weight with edit/regenerate so users don't send before reading.

### A10. Nielsen Norman Group

**Error-message guidelines** https://www.nngroup.com/articles/error-message-guidelines/
- Visibility: near the source; redundant indicators (color + icon + text); prominence proportional to severity; don't show errors prematurely (real-time checks only where errors are common).
- Communication: human-readable, no codes unless needed; precise; constructive advice; positive, non-blaming tone; no jokes in routine errors; brief education with links.
- Efficiency: prevent errors; preserve input; offer one-click corrections.

**Confirmation dialogs** https://www.nngroup.com/articles/confirmation-dialog/
- Only for consequential actions (destroys work, costs money, irreversible); prefer undo where possible.
- Overuse causes habituation (people click "Yes" automatically).
- Be specific: restate the request with identifiers (file name, count, amount); generic "Are you sure?" gives nothing to check.
- Descriptive verb labels ("Delete file" / "Keep file"), not Yes/No.
- Avoid a default "Yes"; often no default is best.
- For the most severe rare actions, require a nonstandard action (type a word).

**Empty states** https://www.nngroup.com/articles/empty-state-interface-design/
- Never leave blank: users can't tell loading vs failure vs nothing.
- Don't show "No records" while still loading.
- Learning cues in context (e.g., "Star your favorites to list them here").
- Direct pathway: button/link to start the task; docs link; vague instructions are not enough.

**Placeholders in form fields are harmful** https://www.nngroup.com/articles/form-design-placeholders/
- 8 problems: memory strain when hint disappears; hard to review; hard to fix errors; keyboard users skip them; filled-looking fields get missed; mistaken for defaults; extra deletion effort; low contrast and inconsistent screen-reader support.
- Use persistent labels and hints outside the field; placeholder only for non-essential info.

**Progress indicators** https://www.nngroup.com/articles/progress-indicators/
- Immediate feedback on every action; progress indicator for anything over about 1 s.
- Looped spinner for about 2-10 s, with text saying what's loading ("Loading comments…").
- Percent-done for 10 s or more; also for record series ("Updating address 3 of 50"); show a rough, padded time estimate for >10 s; "Step X of Y" when steps vary.
- Offer cancel for long operations. Avoid static "Loading…" alone and avoid "don't click again" warnings.

**Indicators, validations, notifications** https://www.nngroup.com/articles/indicators-validations-notifications/
- Validations = input errors, contextual, must explain how to fix. Notifications = system events, need more context. Toasts are poor for errors (easily missed).

**AI hallucinations** https://www.nngroup.com/articles/ai-hallucinations/ ; **AI review summaries** https://www.nngroup.com/articles/ai-reviews/
- Generic small-print disclaimers ("can make mistakes") are ignored; place warnings where inaccuracy matters.
- First-person uncertainty phrasing ("I'm not sure") outperformed impersonal phrasing in a cited study; use uncertainty language mainly for low-confidence outputs. (Conflicts with Fluent's "avoid I think/I believe"; resolution: state uncertainty plainly; avoid emotional/opinion verbs.)
- Confidence: numeric only when reliable and when several options are close; otherwise categorical High/Medium/Low.
- Citations as drill-down links/cards; show number and trustworthiness of sources; citations alone can create false trust.
- A "Powered by AI" tag alone doesn't build trust, but a visible label still belongs.

### A11. AI-generated content labeling and disclaimers (cross-system)

| System | Label | Disclaimer / review wording pattern | Other rules | URL |
|---|---|---|---|---|
| IBM Carbon | AI label (component) on every AI instance; opens explainability popover | Not specified; popover template: Overview / Supporting details / Artifacts & resources / Additional actions | Revert-to-AI after user edits; don't use label decoratively or as "regenerate" trigger | https://carbondesignsystem.com/guidelines/carbon-for-ai/ |
| Microsoft Fluent 2 | Consistent badge/label at every entry point; keep AI distinct from humans (names, avatars) | Approved disclaimer required on all AI output, recommend verification | No anthropomorphism ("I feel/think/believe", "understand", "remember"); no sycophancy; show sources; let users approve/reject agent actions; neutral feedback labels | https://fluent2.microsoft.design/responsible-AI/ |
| Red Hat | At least one visual AND one verbal indicator (icon + "AI" tag) | Warning: "[Feature] uses AI. Check for mistakes."; info: don't enter personal/sensitive info | Icon before text; no tooltips for notices; label AI summaries; don't label each AI image | https://ux.redhat.com/ai-guidelines/transparency-notices/ |
| Wikimedia Codex | Text label preferred over icon (robot icon supports, never replaces) | Pattern: output can be wrong/incomplete + how + what to do ("Machine translations can be wrong or incomplete. Check important information.") | People are active subjects; machine output passive ("generated by"); don't present the system as partner/teammate; show confidence/sources; explain feedback use; avoid thumbs scales | https://doc.wikimedia.org/codex/latest/style-guide/machine-assistance.html |
| Intuit | Say clearly when AI drafted something | "Review before [action]" near content/CTA; short, calm disclaimer (e.g., "[Brand AI] can make mistakes."); legal approves | Outcome-first ("12 bills matched. Review the two flagged payments."); don't oversell; "I" only in chat; "we" = company not AI; passive OK outside chat; thinking states: name task, real progress, restate ETA | https://contentdesign.intuit.com/ai/ux-patterns/ ; https://contentdesign.intuit.com/ai/writing-about-ai/ |
| Salesforce | Sparkles icon | Review/confirm step before save/send ("mindful friction") | Edit, regenerate, citations, feedback; equal visual weight for send vs edit | https://salesforce.com/news/stories/ai-trust-patterns |
| SAP Fiori (search snippet; page blocked) | AI notice label; short form "Created with AI" | Reminds users to double-check accuracy; local notice mandatory in high/very-high impact decisions | Global vs local notice | https://www.sap.com/design-system/fiori-design-web/v1-139/foundations/best-practices/global-patterns/ai-notice-base-concept |
| NN/g | Visible label needed but not sufficient | Contextual warnings beat generic footers | Categorical confidence; citations drill-down | https://www.nngroup.com/articles/ai-hallucinations/ |

Converging AI rules:
1. Always mark AI-generated or AI-modified content with a consistent text label plus icon, at the level where it appears (field, card, section). Text label must not rely on the icon alone.
2. Put a short, calm, specific limitation + action line next to the output: "[what] can be wrong or incomplete. Check [what matters] before [action]." Strength scales with stakes (price estimates, legal/ownership info, contract terms need stronger, contextual warnings and a mandatory review step).
3. Review before commit: AI output never auto-publishes/sends; the commit button sits after a review affordance; edit and regenerate are as prominent as send.
4. Outcome-first, not technology-first copy; don't oversell ("handles everything"); no anthropomorphic verbs (thinks, understands, decides, feels); chat may use "I" functionally, non-chat uses passive/neutral.
5. Show sources/inputs and, when reliable, categorical confidence (High/Medium/Low) rather than false-precision percentages.
6. Allow revert to original AI suggestion and to human content; remove AI label once a human rewrites it (Carbon).
7. Loading for AI: name the real task and real steps; no fake progress.
8. Privacy line where users type into AI: don't enter personal/sensitive info (Red Hat).
9. Feedback with clear purpose statement; neutral labels.

### A12. Localization and text expansion

- Material 3: other languages average 1.5x the length of English; avoid dynamic text in titles; give translators context (message descriptions). https://m3.material.io/foundations/content-design/global-writing/word-choice
- IBM expansion table (via W3C): English source up to 10 chars -> translated text 200-300% of source length; 11-20 -> 180-200%; 21-30 -> 160-180%; 31-50 -> 140-160%; 51-70 -> 151-170% (sic in source); over 70 -> 130%. Shorter strings expand proportionally more. Design for reflow, no fixed-width containers, don't abbreviate to fit. https://www.w3.org/International/articles/article-text-size
- Vietnamese-specific: no standards-body figure found. One vendor blog (AppTweak, ASO) suggests 30-35% more space English->Vietnamese, as a rule of thumb. https://www.apptweak.com/en/aso-blog/how-to-localize-your-app-in-vietnamese
- Practical inference for a Vietnamese-first product (not from sources): Vietnamese words are space-separated syllables, so line breaks can split compounds ("Cài | đặt"); use non-breaking spaces for short labels if needed; stacked diacritics (ệ, ẫ, ổ) need generous line-height and can clip in fixed-height chips/buttons; uppercase Vietnamese is harder to read and diacritics collide (another reason for sentence case); measure length limits in Vietnamese characters with real strings; if any English UI exists, budget per the IBM table for short strings.
- Carbon: "AI" abbreviation localizes (IA, KI); in Vietnamese UI "AI" is widely used.
- GOV.UK: localize the hidden "Error:" prefix (Vietnamese "Lỗi:").
- Atlassian/Polaris: never hardcode or hand-format dates/numbers; let the i18n library format, designers specify length. (Vietnam locale vi-VN: dd/mm/yyyy, "." thousands separator, "," decimal separator, currency "₫"/"đ"/"VND" after the amount, 24-hour time common. These locale facts are general knowledge, verify in CLDR.)

---

## PART B. Converging rules per component (synthesis)

Legend: [P] Polaris, [A] Atlassian, [C] Carbon, [M] Material 3, [MS] Microsoft, [G] GOV.UK, [I] Intuit, [MC] Mailchimp, [S] Salesforce, [N] NN/g.

### B1. Buttons / CTAs
- Verb + object, sentence case, no articles, no end punctuation [P][A][I][M]. Common actions may be verb-only when context is unambiguous (Save, Edit, Close) [P].
- Name the outcome, not the mechanism: "Create order" not "New order"; "Buy shipping label" not "Buy" [P]; avoid "OK", "Done", "Submit", "Next/Continue" when a specific verb exists [A][C][M][I][Wikimedia].
- Length: 1-2 words [A][C actionable][M notifications][MS "a couple short words"]; Intuit: 2 ideal, 3 OK, 4 rare, < 24 characters.
- Same verb for the same action everywhere ("Delete product" / "Delete listing"), no synonyms [P live][MS].
- Primary button mirrors the dialog/page title [A modal][C][Wikimedia]; in multi-step flows the final "Next" becomes the action name [C].
- Destructive: verb names the destruction ("Delete 3 listings"); same verb in title and button [I]; destructive never as tertiary action [P].
- Pairing: one primary per view [P banner][C]; primary right, dismiss left [A][M][I][C]; max two actions in dialogs [M].
- No confirmshaming, no ALL CAPS, no emoji or "!" [I].
- Links: never "click here"/"here"; avoid bare "Learn more" (if used, max one per screen and give an accessible name naming the destination) [P][G][MC][I]; Intuit length 8 chars to 6-8 words (~55 chars).
- Icon-only buttons need an accessible name describing the action ("Search"), and aria-label must contain visible text [P].

### B2. Titles / headings
- Sentence case everywhere [all].
- No end period/colon [MS][A][M][P]; avoid questions in general headings [A], except confirmation dialogs (question) [P][I][M "statement or question"].
- Front-load the key word [MS][G][M]; describe the content that follows [G].
- Noun phrase for navigational/section headings ("Custom reports") [P]; verb phrase/action-oriented for task and empty-state headings ("Create orders and send invoices") [P][A "start UI headings with an action verb"][C "Start by adding data assets"].
- Message titles 3-4 words excluding articles [A]; notification title < 29 chars [M]; avoid gerunds in UI headings [A].
- Don't repeat the page title in subtitles; don't repeat title in body [P][A].

### B3. Labels, helper text, placeholders, tooltips
- Label: always visible, outside/above the field, 1-3 words, noun form, sentence case, no colon [C][G][P][I]. Question labels OK in step-by-step flows [I][G].
- Helper/hint text: one short sentence, persistent, need-to-know only (format, where to find info, how it's used); not longer than the input [C]; no full stop and no links [G]; doesn't repeat label [P].
- Placeholder: default none; never the label, never instructions or required format, never the only place for critical info [P][C][G][I][N]. Allowed for search fields and anonymized non-essential examples [P][C].
- Mark the minority: "(optional)" if most required; "(required)" if most optional; consistent product-wide [C][I].
- Units: prefix/suffix (₫, m²) plus unit in the label text [G].
- Tooltips: sentence case, concise, supplementary only; never errors, account-critical info, or anything needed to complete the task [P][C]; no tooltips on AI notices [Red Hat].

### B4. Error messages
- Formula: what happened + how to fix (+ why, only if it helps; + consequence if not fixed) [P][A][MS][G][N].
- Validation (inline, field) vs system errors: field errors under/near the field, after blur not mid-typing, keep user input, error summary at top for multi-field forms [G][P live][C][I][N]; system failures use toast/banner/page states, not field errors [G][S].
- Inline field error: imperative instruction for empty ("Enter [label]"), description for rule breaches ("[Label] must be 35 characters or less") [G]; reuse the label wording [G].
- One message per cause; no generic "An error occurred" / "This field is required" [G][MS].
- Tone: neutral, calm, no blame (make the system/object the subject: "Couldn't save" not "You failed to"), no humor, no "oops/whoops/hmm" [A][I][G][MC][P live][MS].
- Avoid: invalid/valid, error, wrong, fail, illegal, forbidden, prohibited, denied, declined, bad, you forgot, please, sorry (sorry only for serious company-caused failures) [G][I][MS][A][M].
- Error codes hidden from users (log them) [I][N][P live].
- Length: title 3-4 words; body 1-2 sentences [A]; inline under two lines [C].
- If no fix is known, say so plainly and give the next best action ("Refresh to try again") [P][A]. Don't invent causes [A].
- Accessibility: color + icon + text; hidden "Error:" prefix (localized) [G][N][P].

### B5. Empty states
- Types: first use / blank slate; no results (search/filter); cleared or task complete; error/permission (data exists but can't show) [A][C][I][N].
- Structure: headline (required, one line) + body (optional, 1-2 sentences, why empty + what next) + up to 2 CTAs (primary verb+noun, secondary "learn"/docs) [I][A][P][C].
- Headline positive and action-oriented ("Start by adding data assets" not "You don't have any data assets") [C][P].
- No-results: suggest concrete recovery (change filters, broaden area, clear filters) [I][C].
- Cleared/complete: brief celebration, proportionate; recurring states stay plain [A][I].
- Don't show "No results" while still loading [N]; never blank; no "Oops", "Hmm" [I]; illustrations decorative (alt="") [P].

### B6. Toasts / snackbars / notifications
- Toast text: noun + past-tense verb ("Listing saved", "Link copied") [P][I][A tense rule]; no "successfully", no "!", no articles, no end period [I][A][P].
- Length: <= 3 words [P live]; 1 line (2 on mobile) [M]; <= 3 lines max [C].
- One action max, 1 verb (Undo, Retry, View) [P][M][C 2 words]; no "OK/Dismiss/Cancel" as toast action [P].
- Timing: auto-dismiss 4-10 s [M]; toasts with actions persist >= 10 s [P] or until dismissed [C][M]; never auto-dismiss critical info [C].
- Not for errors that need action (easily missed) [P][N]; also show inline feedback (e.g., button label "Saved") because toasts aren't accessible alone [M].
- Success after manual action = toast; after automatic action (autosave) = quiet inline text [S].
- Push notifications: title < 29 chars, collapsed body < 40, expanded < 80, 1-2 buttons of 1-2 words; front-load; no app name; day-of-week instead of "today/tomorrow"; no jokes, no negative emoji; no sensitive info [M][I].

### B7. Confirmation dialogs
- Use only for destructive, irreversible, costly, or others-affecting actions; prefer undo for reversible ones [N][I][M].
- Title: specific verb + object, usually a question ("Delete this listing?", "Discard unsaved changes?") [P][I]; never "Are you sure?", "Warning!", "Sorry..." [M][I][P].
- Body: consequences (what's lost, who's affected, can it be undone) in 1-2 sentences, with identifiers (name, count, amount) [N][I][C]; omit if it repeats the title [I].
- Buttons restate the action ("Delete listing" / "Keep listing" or "Cancel"); no Yes/No/OK [N][I][M][C]. Don't pair "Cancel" with destructive verbs that mean cancel/delete (Intuit) -> Vietnamese adaptation: avoid "Hủy" as the dismiss label when the primary action is itself "Hủy ..." (cancel booking/listing); use "Quay lại"/"Giữ lại".
- No default focus on the destructive action [N]; type-to-confirm only for rare, severe actions [N].
- Max two actions; no "Learn more" third button [M].

### B8. Loading / progress / success states
- Feedback within 100 ms [P]; indicator if > 1 s; spinner + text for 2-10 s; determinate progress / step "X of Y" / time estimate for > 10 s; allow cancel; set expectations for long waits [P][N].
- Skeletons matching final layout; show real content and active controls while loading [P].
- Loading text uses present progressive + ellipsis character ("Loading listings…") [M][N]; never ellipsis on buttons [M].
- Success: name the outcome, no "Success!"/"successfully", no exclamation for routine tasks; include what's next and a way to view or undo [A][P][I]; confirmation pages: outcome + reference number + what happens next + contact [G]; celebrate only real milestones (one "!" max per page) [P][A][M].

### B9. AI-generated content
See A11 converging rules. Key wording patterns:
- Label: "Created with AI" / "AI-generated" / "AI-assisted" + icon [SAP][Red Hat][Carbon].
- Disclaimer: "[X] can be wrong or incomplete. Check [important detail] before [action]." [Wikimedia][Intuit][Red Hat].
- Review gate: "Review before publishing/sending" next to the commit CTA [Intuit][Salesforce].
- Outcome-first status: "12 listings matched. Review 2 flagged items." not "Our AI matched..." [Intuit].

### B10. Numbers, dates, units, terminology, punctuation
- Numerals always [P][A][G][MC]; thousands separators [P][A][M] (locale formatted: vi-VN uses "."); don't hand-format, use i18n library [A][P].
- Ranges: en dash without spaces [P][M] OR "to" for screen readers [A][G]; Vietnamese adaptation: "từ X đến Y" in sentences, en dash in tight tables.
- Open ranges: "and up"/"or more", not "+" or ">" [P].
- Dates: no ordinals [P][A][G]; avoid ambiguous numeric dates for multi-locale audiences [P][A]; relative time up to about 1 week, then absolute, exact time on hover [A][P ladder]; day-of-week in notifications [M].
- Units: space between number and unit ("85 m²"), don't pluralize, unit once at end of series, decimals not fractions, metric [P].
- Currency: amount then code ("$10,000 USD") [P]; GOV.UK no decimals unless needed; abbreviate millions ("M") only to convey volume, not exact values [M] (adaptation: "tỷ"/"triệu" for prices).
- Terminology: one term per concept, no synonyms, maintain a word list [P live][MS][MC][C].
- Punctuation: no periods on single-sentence UI fragments (labels, buttons, tooltips, toasts) [P][M][MS]; Atlassian/Microsoft add periods on full-sentence helper text and messages (choose one rule and apply consistently). Exclamation: avoid; max one per page; never in errors/alerts [P][A][M][MC][MS]. Em dash: avoid in UI, split into two sentences [P][M][A]. Ellipsis: only for in-progress states or truncation; single "…" character; not in buttons/menus/placeholders [P][M][A]. No "&" in body text [P][A][G][MC]; no "e.g./i.e./etc." [A][M][G][MC]; no ">" for paths [A]; no ALL CAPS [M][G][I].
- Pronouns: "you/your" for the product addressing the user; "I/my" only when the user speaks (consent checkbox) [P][M][G]; don't mix "my" and "your" on one screen [M]; "we" sparingly, only when a human/company acts [P][M].
- Modal verbs: "need" for required steps; "must" only for legal requirements; "can" for optional [P][G].

### B11. Accessibility of copy
- Link text meaningful out of context; no "click here" [G][MS][MC][P].
- Input-neutral verbs ("select", not "click/tap") [G][MS].
- No directional/sensory-only cues ("button on the right", "green button") [G][MS][MC].
- Spell out symbols (&, +, ~, >) [MS][A]; ranges with words when screen readers matter [A][G].
- Alt text: purpose-based, short, no "image of", decorative alt="" [P][MC]; icon buttons labeled by action [P].
- Errors: text + icon + color; programmatic association (aria-describedby); localized hidden "Error:" prefix [G][P].
- Toasts: not the only channel; actionable ones persist >= 10 s [P][M].
- Hints: no links inside (not announced) [G]; keep hints short (read on every focus) [G].
- Set lang attributes for mixed-language strings [P].

### B12. Length and character guidance (numbers collected)
| Element | Guidance | Source |
|---|---|---|
| Button | 1-2 words; Intuit 2 ideal, max 4, < 24 chars | A, C, M, I |
| Link | >= 8 chars, <= 6-8 words (~55 chars); max one "Learn more" per screen | I, P |
| Form label | 1-3 words | C |
| Helper/hint | 1 short sentence; not wider than input | G, C |
| Message title (error/warning/success) | 3-4 words excl. articles | A |
| Message body | 1-2 sentences | A, P banner |
| Inline notification | < 2 lines | C |
| Toast | <= 3 words (P); 1 line, 2 on mobile (M); <= 3 lines (C) | P, M, C |
| Toast/snackbar action | 1 verb / <= 2 words | P, C |
| Push title / body | < 29 / < 40 collapsed / < 80 expanded chars | M |
| SMS | < 160 Latin, < 134 non-Latin | M |
| Snackbar line length (wide) | 40-60 chars ideal | M |
| Sentence | <= 25 words; paragraph <= 5 sentences | G |
| Reading level | US grade 7 (P); grade 5-8 for error explanations (I) | P, I |
| List | <= 6 items | A |
| Form (single page) | show all fields if < 6 inputs | I |
| Translation expansion | avg 1.5x (M); short strings up to 2-3x (IBM via W3C); EN->VI 30-35% (vendor estimate) | M, W3C, AppTweak |
| Timing | feedback 100 ms; indicator > 1 s; spinner 2-10 s; % done >= 10 s; toast 4-10 s; action toast >= 10 s | P, N, M |

---

## PART C. How the best systems structure content guidance (model for the skill)

Observed structures:
1. **Polaris**: Fundamentals (short principles) -> Voice & tone (voice attributes as "X, not Y" pairs + 8 tone contexts, each with Do/Don't) -> Grammar & mechanics (alphabetical topics, each a rule + Do/Don't) -> Content guidelines embedded in every component page (Title / Body / Primary action / Secondary action, each with Do/Don't) -> Patterns (error messages with an anatomy and paired Do/Don't examples covering banner, toast, page, inline).
2. **Atlassian**: 5 pages. "Designing messages" uses one fixed template per message type (purpose -> title rules -> body rules -> CTA rules -> tone -> patterns -> accessibility). Tone matrix: context x user feeling x tone. Very copyable.
3. **Salesforce**: decision framework (type x component x state) with If... Then... rules and a worked example; principles as "X, not Y".
4. **Intuit**: organized by situation and audience (Talking to customers: bad news, celebrations, consent, money terms, security) plus Product & UI per component, a dedicated AI section, an A-Z word list and an AI word list. Errors include a severity-to-tone table.
5. **GOV.UK**: reusable message templates per error type inside each component page ("Enter [x]", "[x] must be [n] characters or less"), plus a separate A-Z style guide.
6. **Mailchimp / Microsoft**: voice as balanced trait pairs; short "top 10" summary; A-Z word list; separate accessibility and translation chapters.
7. **Material 3**: style guide split into best practices / word choice / grammar & punctuation; global writing chapter; character counts in the notifications chapter; component pages hold component-specific copy rules.

Recommended skill layout (synthesis):
- SKILL.md: when to use; the 10-12 non-negotiable rules; decision flow (what message type -> which component -> which template); review checklist.
- references/voice-tone.md: voice chart (3-4 traits, each "là X, không Y" + do/don't) and tone matrix (context x user state x tone x example), including a severity-to-tone table for errors (Intuit model).
- references/components/*.md: one file per component with an identical template: Purpose & when to use / Anatomy & length limits / Rules / Do-Don't pairs (Vietnamese) / Fill-in templates / Accessibility / Localization notes. Components: buttons & links, titles, forms (label/helper/placeholder/validation), errors, empty states, toasts & notifications, dialogs & confirmations, loading & success, AI content.
- references/message-decision.md: Salesforce-style If... Then... table mapping scenarios (listing saved, upload failed, search no results, payment pending, session expired, offline) to component + template.
- references/error-templates.md: GOV.UK-style template library per error type and per field (phone, price, area, address, date, file upload).
- references/mechanics.md: punctuation, capitalization (sentence case), numbers, dates, currency, units, ranges, abbreviations for vi-VN.
- references/word-list.md: A-Z table (Use / Don't use / Note), banned words (invalid, oops, successfully...), domain terms (one term per concept).
- references/ai-content.md: labeling, disclaimer formula, review gates, anthropomorphism rules.
- Every rule carries at least one Do/Don't pair; rules phrased as imperatives; numbers in tables; sources cited.

---

## PART D. Source list (most useful first)
1. Intuit Content Design (actions, confirmations, errors, empty states, fields, AI): https://contentdesign.intuit.com/
2. Atlassian Designing messages (error/warning/success/empty templates): https://atlassian.design/foundations/content/designing-messages
3. GOV.UK Error message component (templates, banned words): https://design-system.service.gov.uk/components/error-message/
4. Shopify Polaris archived content guidelines (grammar, errors, components): https://github.com/Shopify/polaris-react-archive/tree/main/polaris.shopify.com/content ; live: https://shopify.dev/docs/apps/design/content
5. Material 3 content design (style guide, global writing, notifications) + dialogs/snackbar: https://m3.material.io/foundations/content-design/overview
6. IBM Carbon patterns (forms, empty states, dialogs, notifications) + Carbon for AI: https://carbondesignsystem.com/patterns/forms-pattern/ ; https://carbondesignsystem.com/guidelines/carbon-for-ai/
7. NN/g: error messages, confirmation dialogs, empty states, placeholders, progress indicators: https://www.nngroup.com/articles/error-message-guidelines/
8. Microsoft Style Guide (top 10, global writing tips, accessibility, bias-free) + Windows writing style: https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice
9. Salesforce Lightning messaging framework (archived): http://spring-21.lightningdesignsystem.com/guidelines/messaging/states/
10. Mailchimp Content Style Guide (voice/tone, translation, accessibility): https://styleguide.mailchimp.com/
11. AI labeling: Fluent 2 Responsible AI https://fluent2.microsoft.design/responsible-AI/ ; Red Hat transparency notices https://ux.redhat.com/ai-guidelines/transparency-notices/ ; Wikimedia Codex machine assistance https://doc.wikimedia.org/codex/latest/style-guide/machine-assistance.html
12. Text expansion: W3C (IBM table) https://www.w3.org/International/articles/article-text-size
