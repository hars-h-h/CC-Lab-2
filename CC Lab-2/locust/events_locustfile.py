from locust import HttpUser, task, between

class EventsUser(HttpUser):
    host = "http://127.0.0.1:8000"
    wait_time = between(0, 0)

    def on_start(self):
        self.params = {"user": "locust_user"}

    @task
    def view_events(self):
        self.client.get("/events", params=self.params, name="/events")
