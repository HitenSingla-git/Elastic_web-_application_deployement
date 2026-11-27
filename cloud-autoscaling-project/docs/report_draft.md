# Elastic Web Application Deployment on AWS Using Auto Scaling, Load Balancing and Cost Monitoring

UCS531 Cloud Computing | Daksh (1024030874), Mantavya Walia (1024030894), Hiten Singla (1024030877) | Faculty advisor: Dr. Anil Singh

> Maximum 5 pages. Replace every [bracket] with your own measured results. Delete this note before submitting.

## 1. Introduction
Cloud computing provides on-demand, elastic resources that can be provisioned and released with minimal management effort. Elasticity is one of its defining benefits: capacity follows demand. This project demonstrates elasticity in practice by deploying a Flask web application on Amazon Web Services with automatic horizontal scaling, and by quantifying the effect on performance and cost.

## 2. System architecture
Users reach the application through an internet-facing Application Load Balancer (ALB) placed in two Availability Zones of the [region] region. The ALB forwards HTTP requests to a target group of EC2 instances managed by an Auto Scaling Group (minimum 1, maximum 4). Instances are created from a Launch Template that installs the application from a GitHub repository and runs it with gunicorn under systemd. Application data (a simple task list) is stored in DynamoDB, so instances are stateless and can be added or removed freely.

Security follows least privilege: the ALB security group accepts HTTP from the internet, and the instance security group accepts HTTP only from the ALB. Instances reach DynamoDB through an IAM role limited to the required table actions, so no access keys are stored on servers. CloudWatch collects metrics and an SNS topic emails scaling events.

![Architecture](architecture-diagram.png)

## 3. Implementation
**Application.** A Flask app exposes a web page, a REST API for tasks, a /health endpoint for the ALB health check, and a /load endpoint that keeps the CPU busy for a configurable time. The home page shows the ID of the instance that served the request, so load balancing is visible.

**Scaling policy.** A target-tracking policy keeps average CPU utilization near [50] percent. When load pushes CPU above the target, the group launches instances up to the maximum; when load drops, it terminates instances down to the minimum. An instance warm-up of [120] seconds avoids distorting the metric.

**Monitoring.** A CloudWatch dashboard tracks in-service instance count, average CPU, ALB request count and target response time.

**Load testing.** Locust generates a staged workload: 5 users, a spike to 60 users, back to 5, then stop. The same test was run on (a) a fixed single instance and (b) the auto-scaled group.

**Deployment.** The AWS resources are defined in a CloudFormation template (infra/cloudformation.yaml), which makes the setup repeatable.

## 4. Results
| Metric | Fixed (1 instance) | Auto-scaled |
|---|---|---|
| Median response time during spike | [ ] ms | [ ] ms |
| 95th percentile response time | [ ] ms | [ ] ms |
| Error rate | [ ] % | [ ] % |
| Peak instance count | 1 | [ ] |
| Time from spike start to first new instance in service | n/a | [ ] min |
| Time from load stop to scale-in | n/a | [ ] min |

[Insert CloudWatch graph of CPU and instance count.]
[Insert Locust chart for both runs.]

Discussion: [In your own words: how long scale-out took, whether response times recovered, any errors during warm-up.]

## 5. Cost analysis
A fixed fleet of 4 instances sized for peak load was compared with the auto-scaled group, whose measured average size was [ ] instances, over one month (730 hours). The load balancer cost is the same in both.

| Configuration | Monthly cost (USD) |
|---|---|
| Fixed, 4 instances 24/7 | [ ] |
| Auto-scaled, average [ ] instances | [ ] |
| Saving | [ ] % |

Prices taken from the AWS pricing page for [region] on [date]. See cost/cost_calc.py.

## 6. Challenges and limitations
[Write about problems you actually faced.] Limitations of the design: CPU is only one scaling signal; scale-out takes a few minutes, so very sudden spikes may briefly degrade performance; the application is deliberately simple.

## 7. Conclusion
The project shows that a load balancer, an Auto Scaling Group and managed storage let a web application adapt to changing demand automatically. [Summarize your measured improvement in response time and cost.] Future work: scheduled scaling, Spot Instances, request-count scaling.

## References
1. Buyya, R., Broberg, J. and Goscinski, A., Cloud Computing: Principles and Paradigms, MIT Press, 2011.
2. Amazon Web Services documentation: EC2 Auto Scaling, Elastic Load Balancing, Amazon CloudWatch, Amazon DynamoDB, AWS CloudFormation.
3. Project repository: [GitHub URL].
