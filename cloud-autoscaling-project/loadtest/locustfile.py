"""
Load test with Locust.
Run:  locust -f locustfile.py --host http://YOUR-ALB-DNS-NAME
Open http://localhost:8089 for the UI, or run headless:
      locust -f locustfile.py --host http://YOUR-ALB-DNS-NAME --headless --csv results

The StagesShape below ramps load up and down automatically, which gives you
a clean "calm -> spike -> calm" graph for scale-out and scale-in.
"""
from locust import HttpUser, LoadTestShape, task, between


class WebUser(HttpUser):
    wait_time = between(0.5, 1.5)

    @task(1)
    def home(self):
        self.client.get("/")

    @task(3)
    def heavy(self):
        self.client.get("/load?seconds=1", name="/load")


class StagesShape(LoadTestShape):
    # (end_time_seconds, users, spawn_rate)
    stages = [
        (120, 5, 1),     # 0-2 min:   calm
        (600, 60, 5),    # 2-10 min:  spike, watch instances launch
        (900, 5, 5),     # 10-15 min: calm again
        (1200, 0, 5),    # 15-20 min: stop, watch scale-in
    ]

    def tick(self):
        t = self.get_run_time()
        for end, users, rate in self.stages:
            if t < end:
                return users, rate
        return None
