"""
Cost comparison: fixed fleet sized for peak vs auto-scaled fleet.

IMPORTANT: look up current prices for your region on the AWS pricing page
(or Pricing Calculator) and update the constants below before using results
in your report. The defaults are placeholders.

Edit AVG_INSTANCES using the real average from your CloudWatch
GroupInServiceInstances metric.
"""
INSTANCE_HOURLY = 0.0116   # USD per instance-hour (placeholder, verify)
ALB_HOURLY = 0.0225        # USD per ALB-hour (placeholder, verify)
HOURS_PER_MONTH = 730

PEAK_INSTANCES = 4         # fixed fleet sized for peak
AVG_INSTANCES = 1.6        # replace with measured average from CloudWatch

fixed = PEAK_INSTANCES * INSTANCE_HOURLY * HOURS_PER_MONTH + ALB_HOURLY * HOURS_PER_MONTH
auto = AVG_INSTANCES * INSTANCE_HOURLY * HOURS_PER_MONTH + ALB_HOURLY * HOURS_PER_MONTH
saving = (fixed - auto) / fixed * 100

print(f"{'Setup':<28}{'Monthly cost (USD)':>20}")
print(f"{'Fixed (' + str(PEAK_INSTANCES) + ' instances 24/7)':<28}{fixed:>20.2f}")
print(f"{'Auto-scaled (avg ' + str(AVG_INSTANCES) + ')':<28}{auto:>20.2f}")
print(f"\nSaving: {saving:.1f}% (ALB cost is the same in both setups)")
