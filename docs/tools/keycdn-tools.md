# KeyCDN Tools

**URL**: https://tools.keycdn.com/  
**Best for**: Single-asset performance (TTFB, DNS, TLS) from multiple global locations; quick CDN/latency checks  
**Cost**: Fully free

## How to Use

### Performance Test (single asset)
1. Go to https://tools.keycdn.com/performance
2. Enter any URL (HTML page, CSS, JS, image, API endpoint).
3. Run the test – results appear from ~10 locations worldwide.
4. Compare DNS, Connect, TLS, and TTFB per location.

### Website Speed Test
Also available for a full-page waterfall from selected locations.

Other useful tools on the same site: HTTP Header Checker, HTTP/2 Test, DNS, Ping, Traceroute.

## Key Metrics Provided

- Per-location timings: DNS, Connect, TLS handshake, TTFB, Total
- HTTP status code per location
- Response headers (useful for cache HIT/MISS, CDN edge location, compression)
- Full-page waterfall when using the Website Speed Test

## Real-World Example

**Scenario**: Users in Asia report high latency on an API endpoint that should be cached by a CDN.

1. Run the Performance Test on the API URL.
2. Results show TTFB < 50 ms in North America and Europe but 400–600 ms in Singapore and Tokyo, with `X-Cache: MISS` headers in Asia.
3. **Root cause**: CDN configuration or origin shielding not covering Asia properly, or cache key issues.
4. **Action**: Adjust CDN rules / geo-routing; verify cache headers; re-test until Asia TTFB is comparable.
5. Document the before/after location table in the incident ticket.

**Support tip**: Ideal for isolating pure network/server response time without the noise of a full browser render.
