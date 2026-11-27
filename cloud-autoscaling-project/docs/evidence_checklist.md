# Evidence to capture (these become your report figures and slides)

Tick each item as you capture it.

## Deployment
- [ ] CloudFormation stack status CREATE_COMPLETE (screenshot)
- [ ] App home page showing an instance ID (two screenshots with different IDs)
- [ ] Target group with all targets healthy
- [ ] Auto Scaling Group details page (min, max, desired, policy)

## Baseline run (stack with MaxSize=1, MinSize=1, DesiredCapacity=1)
- [ ] Locust results chart (users, response time, failures)
- [ ] Locust statistics table (median, 95th percentile, failures)
- [ ] CloudWatch dashboard during the run

## Auto-scaled run (stack updated to MinSize=1, MaxSize=4, DesiredCapacity=2)
- [ ] Locust results chart
- [ ] Locust statistics table
- [ ] Dashboard showing CPU rising and instance count increasing
- [ ] Auto Scaling Group Activity tab with launch events (note the timestamps)
- [ ] Dashboard after the load stops showing scale-in
- [ ] SNS notification email

## Cost
- [ ] Average in-service instance count (from the dashboard, over the test period)
- [ ] Current price per instance-hour and per ALB-hour from the AWS pricing page (note the date)
- [ ] Output of python cost/cost_calc.py with your real numbers
- [ ] AWS Budgets page showing your alert

## Cleanup
- [ ] Stack deleted (screenshot of DELETE_COMPLETE)
