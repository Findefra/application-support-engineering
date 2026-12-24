# Customer-Facing Status Communication Templates

**Document Type:** Communication Playbook  
**Audience:** Application Support, Incident Commanders, Communications / Status Page owners  
**Purpose:** Clear, consistent, professional external messaging during application performance or availability incidents  
**Companion to:** [Application Performance Monitoring & Support Runbook](application-performance-monitoring-runbook.md)  
**Last Updated:** 2026-12-23

---

## Guiding Principles

1. **Be honest and clear** — Never minimize impact. Customers prefer transparency.
2. **Lead with impact** — What users experience first, then technical detail (if needed).
3. **State what you know and what you don’t** — Avoid speculation.
4. **Give next update timing** — Even if the update is “still investigating.”
5. **Use plain language** — Avoid internal jargon (p99, SEV-1, LCP, etc.).
6. **Update on a predictable cadence** during major incidents (every 30–60 minutes for SEV-1).
7. **Close the loop** — Always post a resolution and, when appropriate, a brief root-cause summary.

---

## Channels & Tone

| Channel | Tone | Length | Typical Use |
|---------|------|--------|-------------|
| Status Page | Professional, factual | Short–medium | Primary source of truth |
| Email / In-app banner | Empathetic, concise | Short | Direct customer notification |
| Social (X / LinkedIn) | Brief, calm | Very short | Amplify status page |
| Support ticket / chat reply | Helpful, personal | Medium | Individual customer responses |
| Executive / VIP briefing | Precise, impact-focused | Medium | High-touch customers |

---

## Template Set

### 1. Investigating (Initial Notification)

**Status Page / Public**

```
Investigating – Service Degradation

We are currently investigating reports of slower than normal performance / intermittent errors affecting [product or journey, e.g., checkout / login / dashboard].

Some customers may experience delays or difficulty completing actions.

Our team is actively working to identify the cause. We will provide an update within [30 / 45 / 60] minutes.

Posted: [HH:MM UTC] | Next update by: [HH:MM UTC]
```

**Email / In-app**

```
Subject: We’re investigating a performance issue

Hi [Customer / Team],

We’re aware that some users are experiencing slower performance or intermittent issues with [product/feature].

Our team is investigating and working to restore normal service as quickly as possible. We’ll share another update shortly.

Thank you for your patience.

— [Company] Support / Status Team
```

**Social (short)**

```
We’re investigating reports of slower performance affecting [product]. Our team is on it. Updates: [status page link]
```

---

### 2. Identified / Working on a Fix

**Status Page**

```
Identified – Working on a Fix

We have identified the cause of the performance degradation affecting [product/journey].

Impact: [e.g., Increased load times and intermittent failures for checkout in some regions]

Our engineers are implementing a fix. We expect improvement shortly and will confirm once service has stabilized.

Posted: [HH:MM UTC] | Next update by: [HH:MM UTC]
```

**Email / In-app**

```
Subject: Update – We’ve identified the issue

Hi [Customer / Team],

We’ve identified the cause of the recent performance issues with [product/feature] and are actively applying a fix.

Some users may still experience slower response times until the fix is fully rolled out. We’ll confirm once things are back to normal.

Thank you for your patience.

— [Company] Support
```

---

### 3. Monitoring (Fix Applied)

**Status Page**

```
Monitoring – Fix Deployed

A fix has been deployed for the performance issue affecting [product/journey].

We are closely monitoring the service to confirm that performance has returned to normal for all users.

If you continue to experience problems, please clear your cache/refresh or contact support.

Posted: [HH:MM UTC] | Next update by: [HH:MM UTC] (or earlier if needed)
```

**Email / In-app**

```
Subject: Update – Fix deployed, monitoring closely

Hi [Customer / Team],

We’ve deployed a fix for the recent performance issues. Our team is monitoring to ensure everything is stable.

You should start seeing normal performance. If you still notice problems, please let us know.

— [Company] Support
```

---

### 4. Resolved

**Status Page**

```
Resolved

The performance issue affecting [product/journey] has been resolved.

Normal service has been restored. We apologize for any inconvenience this may have caused.

A brief summary of the incident will be available in our post-incident review (if applicable).

Start: [HH:MM UTC] | Resolved: [HH:MM UTC] | Duration: [X minutes / hours]
```

**Email / In-app**

```
Subject: Resolved – Service restored

Hi [Customer / Team],

The performance issue that affected [product/feature] has been fully resolved and service is back to normal.

We apologize for the disruption and appreciate your patience while we worked through it.

If you have any remaining concerns, our support team is here to help.

— [Company] Support
```

**Social**

```
The performance issue affecting [product] has been resolved. Service is back to normal. Thanks for your patience. Details: [status page link]
```

---

### 5. Partial / Regional Impact

**Status Page**

```
Investigating – Regional Performance Issues

We are investigating elevated latency / errors affecting customers in [region(s), e.g., US-East / Europe].

Customers in other regions should not be impacted.

Our team is working to restore normal performance in the affected area(s). Next update within [30–60] minutes.

Posted: [HH:MM UTC]
```

---

### 6. Degraded Performance (Not Full Outage)

**Status Page**

```
Degraded Performance

We are currently seeing slower than normal response times for [product/journey].

Core functionality remains available, but some actions may take longer to complete.

Our team is investigating and working to improve performance. We will provide another update by [time].

Posted: [HH:MM UTC]
```

---

### 7. Scheduled Maintenance (Pre-Notification)

**Status Page / Email**

```
Scheduled Maintenance

We will be performing scheduled maintenance on [date] from [start time] to [end time] [timezone].

During this window, [product/feature] may be briefly unavailable or experience intermittent interruptions.

We recommend planning around this window. We will post updates if the maintenance extends beyond the planned time.

Thank you for your understanding.
```

---

### 8. Third-Party / Dependency Related

**Status Page**

```
Investigating – Third-Party Dependency Impact

We are currently experiencing issues related to a third-party service that [product] depends on.

This may result in [describe user impact, e.g., delayed payments / slower page loads].

We are working with the provider and implementing mitigations where possible. Updates will follow.

Posted: [HH:MM UTC]
```

---

### 9. Post-Incident Summary (Optional Public Note)

Use only when appropriate (significant incidents or customer demand for transparency).

```
Post-Incident Summary – [Date]

On [date], between approximately [start] and [end] [timezone], some customers experienced [brief impact description].

Cause: [High-level, non-blaming explanation, e.g., “A configuration change combined with elevated traffic caused increased latency in one of our services.”]

Resolution: [What was done, e.g., “We rolled back the change and added additional capacity.”]

What we’re doing to prevent recurrence: [1–3 concrete actions]

We apologize for the impact and thank you for your patience.
```

---

### 10. Individual Support Reply (When a Customer Contacts You)

```
Hi [Name],

Thank you for reaching out. We’re currently investigating a performance issue that matches what you’re describing.

Our team is actively working on it and posting updates here: [status page link]

In the meantime, you can try [simple workaround if available, e.g., refreshing / trying again in a few minutes / using an alternative path].

We’ll keep the status page updated and are happy to help further once service is restored.

Best regards,  
[Your Name]  
[Company] Support
```

---

## Severity-to-Communication Mapping (Guidance)

| Internal Severity | External Communication |
|-------------------|------------------------|
| SEV-1 | Status page + email/in-app + social (as appropriate) + frequent updates |
| SEV-2 | Status page + targeted email/in-app if customer impact is broad |
| SEV-3 | Status page (optional) or internal only unless customers are asking |
| SEV-4 | Usually no public communication |

---

## Quick Checklist Before Publishing

- [ ] Impact described in user terms (not internal metrics)
- [ ] No speculative root cause
- [ ] Next update time stated
- [ ] Links to status page are correct and public
- [ ] Tone is calm, professional, and empathetic
- [ ] Approved by Incident Commander or designated communicator (for SEV-1)

---

## Related Documents

- [Application Performance Monitoring & Support Runbook](application-performance-monitoring-runbook.md)
- [Synthetic Monitoring Alerting Patterns](../synthetic-monitoring/alerting.md)

---

**Customization Note:** Replace bracketed placeholders with your product names, status page URL, support contact, and timezone. Align the templates with your brand voice and legal/comms guidelines before production use.
