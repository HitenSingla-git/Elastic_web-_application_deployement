# Live demo script (about 6-8 minutes)

Do a full dry run the day before. Keep a screen recording of a successful run as a backup.

**Before you start (5 minutes earlier)**
- Stack is deployed with MaxSize=4 and at least 1 healthy instance.
- Tabs open: the app URL, CloudWatch dashboard, EC2 Auto Scaling Group > Activity tab, Locust UI (http://localhost:8089).
- Locust installed and tested against the ALB URL.

**1. Intro (Hiten, 30 s)** State the problem: fixed servers either fail at peak or waste money. Show the architecture diagram.

**2. Show it working (Mantavya, 1 min)** Open the app URL. Refresh several times and point at the instance ID changing: this is the load balancer. Show the Auto Scaling Group settings (min 1, max 4, CPU target 50 percent).

**3. Generate load (Daksh, 2-3 min)** Start Locust with the staged test (or manually ramp to 60 users). Explain that /load burns CPU on purpose.

**4. Watch scaling (Hiten and Mantavya, 2 min)** On the dashboard, show CPU rising, then new instances appearing in the Activity tab and the in-service count increasing. Note that scale-out takes a few minutes: talk through the architecture while you wait, or show a pre-recorded clip of the same moment if time is short.

**5. Results (Hiten, 1 min)** Show your fixed-versus-auto-scaled table and the cost comparison.

**6. Wrap up (all)** Stop the load, mention scale-in will follow. Say what you would improve. Take questions.

**After the demo** Delete the CloudFormation stack so nothing keeps costing money.

**If something fails**
- App URL shows 502/503: instances are still starting or unhealthy. Wait 3-5 minutes, check the target group health in the EC2 console.
- No scale-out: raise users in Locust or lower the CPU target to 40; check the policy exists on the Auto Scaling Group.
- No internet: play the backup recording.
