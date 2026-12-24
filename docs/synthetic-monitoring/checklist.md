# Synthetic Monitoring Implementation Checklist

Use this as a practical rollout and ongoing operations guide.

## Planning

- [ ] Identify 3–5 critical journeys ranked by cost of silent failure
- [ ] Define success criteria and key assertions for each journey
- [ ] Decide target locations that match real user geography
- [ ] Choose frequency per journey criticality
- [ ] Select tooling (or confirm existing platform capability)
- [ ] Identify owners for scripts and alerts

## Scripting & Safety

- [ ] Create dedicated synthetic service accounts (least privilege)
- [ ] Store credentials in secrets manager / platform vault
- [ ] Use stable selectors (roles, labels, data-testid)
- [ ] Prefer conditional waits over fixed timeouts
- [ ] Ensure journeys are non-destructive or self-cleaning
- [ ] Tag synthetic traffic for filtering in analytics and logs
- [ ] Capture screenshots / HAR / console on failure

## Configuration

- [ ] Configure multiple locations for critical checks
- [ ] Set consecutive-failure thresholds (usually 2–3)
- [ ] Require multi-region confirmation for critical alerts
- [ ] Create maintenance window process for deploys
- [ ] Route critical vs warning alerts to appropriate channels
- [ ] Link checks to runbooks and on-call rotation

## Validation

- [ ] Run scripts in staging first
- [ ] Verify alerts fire and route correctly (test intentionally)
- [ ] Confirm synthetic traffic is filtered from business metrics
- [ ] Establish baseline performance numbers before go-live

## Go-Live & Operations

- [ ] Enable production checks with conservative thresholds
- [ ] Monitor flakiness for the first 1–2 weeks
- [ ] Review failed checks weekly and fix root causes of flakiness
- [ ] Monthly review: Are the monitored journeys still the highest value?
- [ ] Track whether synthetics are the first detection source for incidents

## Continuous Improvement

- [ ] Add new journeys only after the initial set is stable
- [ ] Keep scripts in version control when using monitoring-as-code
- [ ] Correlate synthetic failures with APM traces and logs
- [ ] Update thresholds based on real baselines, not guesswork
- [ ] Document common failure modes and response steps in runbooks
