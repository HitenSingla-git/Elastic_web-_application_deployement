# Elastic Web Application on AWS (Auto Scaling + Load Balancing + Cost Monitoring)

UCS531 Cloud Computing project by Daksh (1024030874), Mantavya Walia (1024030894) and Hiten Singla (1024030877). Faculty advisor: Dr. Anil Singh.

A Flask app runs on EC2 instances behind an Application Load Balancer, managed by an Auto Scaling Group that adds and removes instances based on CPU. Data is stored in DynamoDB. CloudWatch and SNS provide monitoring and alerts. A Locust load test and a cost script compare a fixed fleet with the auto-scaled fleet.

![Architecture](docs/architecture-diagram.png)

## What is in this repository
```
app/                 Flask app (gunicorn on EC2)
infra/               cloudformation.yaml (one-step deploy), user-data.sh and IAM policy (manual route)
loadtest/            Locust load test (calm -> spike -> calm)
cost/                Cost comparison script
docs/                Slides, report draft, demo script, evidence checklist, viva prep,
                     architecture diagram, project details PDF, work division PDF
```

## 1. Run locally (no AWS needed)
```bash
cd app
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python app.py            # http://localhost:5000
```

## 2. Deploy to AWS (fastest route: CloudFormation)

1. Push this repo to GitHub and make it **public** (the instances clone it at boot).
2. Set a billing alert first: Billing > Budgets > $5 monthly budget with email.
3. AWS Console > CloudFormation > Create stack > Upload `infra/cloudformation.yaml`.
4. Fill in the parameters:
   - `VpcId`: your default VPC
   - `SubnetIds`: two subnets in different Availability Zones
   - `RepoUrl`: your GitHub repo URL ending in `.git`
   - `AlertEmail`: your email (confirm the SNS subscription email you receive)
   - leave the rest at the defaults (MinSize 1, MaxSize 4, DesiredCapacity 2, TargetCpu 50)
5. Wait for CREATE_COMPLETE (about 5 minutes), then open the `AppUrl` output. Allow 3-5 more minutes for instances to pass health checks.
6. Open the CloudWatch dashboard named in the `DashboardName` output.

The template is lint-checked but was **not deployed by the author**. If the stack fails, open the stack's Events tab, find the first FAILED resource, and use its status reason to fix it. If instances stay unhealthy, check `/var/log/cloud-init-output.log` on an instance (Session Manager or EC2 Instance Connect) to see why the app didn't start.

### Manual route (console)
If you prefer clicking through the console, create the resources in this order: DynamoDB table, IAM role (policy in `infra/ec2-dynamodb-policy.json`), security groups (ALB open on port 80; instances only from the ALB), Launch Template (paste `infra/user-data.sh` after editing `REPO_URL`), target group (health check `/health`), load balancer, Auto Scaling Group (min 1, desired 2, max 4) and a target-tracking policy on average CPU = 50.

## 3. Load test (two runs)
```bash
cd loadtest
pip install -r requirements.txt
locust -f locustfile.py --host http://<ALB-DNS-NAME> --headless --csv results
```
1. **Baseline:** update the stack with `MinSize=1, MaxSize=1, DesiredCapacity=1`, then run the test.
2. **Auto-scaled:** update the stack with `MinSize=1, MaxSize=4, DesiredCapacity=2`, then run the test again.

Record median and 95th percentile response time, error rate, peak instance count, time to scale out, and time to scale in. `docs/evidence_checklist.md` lists everything to capture.

## 4. Cost comparison
Edit the prices and the average instance count in `cost/cost_calc.py` (use the current AWS pricing page for your region and the average from CloudWatch), then:
```bash
python cost/cost_calc.py
```

## 5. Cleanup (important)
Delete the CloudFormation stack (this removes the instances, load balancer, Auto Scaling Group and DynamoDB table). Confirm DELETE_COMPLETE and check the EC2 console for leftovers.

## Documents
- `docs/report_draft.md`: report draft with blanks for your results (max 5 pages when finished)
- `docs/UCS531_Presentation.pptx`: slides with blanks for your results
- `docs/demo_script.md`: step-by-step live demo and what to do if something fails
- `docs/evidence_checklist.md`: screenshots and numbers to capture
- `docs/viva_prep.md`: questions every member should be able to answer
