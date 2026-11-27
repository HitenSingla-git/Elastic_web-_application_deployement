# Viva preparation: be able to answer these in your own words

1. Why is the app stateless, and why does that matter for scaling?
2. What does a target-tracking policy do? Why 50 percent CPU?
3. How does the ALB decide an instance is healthy?
4. Why do instances accept traffic only from the ALB security group?
5. Scaling out versus scaling up: what is the difference?
6. What happens if an instance fails, or an Availability Zone goes down?
7. What are instance warm-up and cooldown, and why do they matter?
8. Why does the instance use an IAM role instead of access keys?
9. How did you calculate the cost saving? What does it leave out?
10. How is this related to virtualization (EC2 instances, hypervisor)?
11. What is CloudFormation and why use it instead of clicking in the console?
12. What would you change for a real production system?
13. Walk through what happens, step by step, from the moment load rises to the moment a new instance serves traffic.
14. Show us where in the code the instance ID is read, and what IMDSv2 is.
