# src/load_test/locustfile.py

from locust import HttpUser, task, between


class DDoSUser(HttpUser):
    """
    Simulated client that hammers the server.

    - Mostly hits /heavy (more expensive).
    - Sometimes hits / (light endpoint).
    """

    # Very short wait time => high request rate per user
    wait_time = between(0.01, 0.05)

    @task(3)
    def heavy_endpoint(self) -> None:
        """
        Hit the heavy endpoint multiple times relative to index.
        """
        self.client.get("/heavy")

    @task(1)
    def index_endpoint(self) -> None:
        """
        Occasionally hit the light index endpoint.
        """
        self.client.get("/")
