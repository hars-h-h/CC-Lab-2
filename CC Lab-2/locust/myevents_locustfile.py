from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    host = "http://127.0.0.1:8000"
    wait_time = between(0, 0)

    def on_start(self):
        self.params = {"user": "locust_user"}

    @task
    def view_my_events(self):
        self.client.get("/my-events", params=self.params, name="/my-events")
