# NOC incident risk summary

This report is based on synthetic telemetry only.

- Model accuracy: 0.950
- High risk rows: 11
- Medium risk rows: 78
- Low risk rows: 151

## Highest risk rows

- 2026-06-01T06:30:00Z | leaf-01 | high | prob=1.00 | bw=90.0% loss=2.07% latency=65.4ms errors=6 cpu=100.0% mem=33.0%
- 2026-06-01T21:45:00Z | firewall-01 | high | prob=1.00 | bw=25.4% loss=0.0% latency=199.7ms errors=19 cpu=50.3% mem=50.1%
- 2026-06-01T15:15:00Z | firewall-01 | high | prob=1.00 | bw=38.5% loss=1.68% latency=88.3ms errors=22 cpu=59.5% mem=71.2%
- 2026-06-01T04:20:00Z | leaf-02 | high | prob=1.00 | bw=97.5% loss=1.92% latency=103.1ms errors=8 cpu=61.9% mem=88.7%
- 2026-06-01T15:15:00Z | spine-01 | high | prob=1.00 | bw=46.4% loss=2.62% latency=74.6ms errors=39 cpu=65.4% mem=65.7%
- 2026-06-01T07:35:00Z | spine-01 | high | prob=1.00 | bw=94.1% loss=0.65% latency=197.5ms errors=8 cpu=61.6% mem=92.3%
- 2026-06-01T16:20:00Z | firewall-01 | high | prob=1.00 | bw=79.7% loss=3.9% latency=28.1ms errors=30 cpu=81.2% mem=80.7%
- 2026-06-01T00:00:00Z | spine-01 | high | prob=0.99 | bw=79.3% loss=2.33% latency=105.5ms errors=20 cpu=58.2% mem=61.3%

## NOC notes

- Review the high-risk links first; most of them combine packet loss, latency, and interface errors.
- If a device keeps showing medium risk during business hours, check capacity headroom and error counters.
- The labels are synthetic and should be treated as training data for lab work only.