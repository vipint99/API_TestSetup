    
import json
from locust import HttpUser, task, between

class MyUserHost1(HttpUser):
    wait_time = between(1, 2)
    host = "http://192.168.122.1:8090"   # sample host , overwrite from input json

    def on_start(self):
        """
        Called when a user starts running.
        Loads data and headers from the file once per user instance.
        """
        try:
            with open("/mnt/locust/locustfiles/request_data.json", "r") as f:
                self.request_config = json.load(f)
        except FileNotFoundError as e :
            print(f"Error: request_data.json not found. {e}")
            self.environment.runner.quit() # Stop the test if file is missing
        except json.JSONDecodeError:
            print("Error: Invalid JSON in request_data.json.")
            self.environment.runner.quit()

    @task
    def post_with_file_data(self):
        target_url=self.request_config.get("target_url", {})
        # self.host=self.request_config.get("target_host", {})
        service=self.request_config.get("target_service", {})
        headers = self.request_config.get("headers", {})
        data = self.request_config.get("data", {})

        self.client.post(f"{target_url}", json=data, headers=headers,name=service)
class MyUserHost2(HttpUser):
    wait_time = between(1, 2)
    host = "http://192.168.122.1:8095"   # sample host , overwrite from input json

    def on_start(self):
        """
        Called when a user starts running.
        Loads data and headers from the file once per user instance.
        """
        try:
            with open("/mnt/locust/locustfiles/request_data_rev.json", "r") as f:
                self.request_config = json.load(f)
        except FileNotFoundError as e :
            print(f"Error: request_data.json not found. {e}")
            self.environment.runner.quit() # Stop the test if file is missing
        except json.JSONDecodeError:
            print("Error: Invalid JSON in request_data.json.")
            self.environment.runner.quit()

    @task
    def post_with_file_data(self):
        target_url=self.request_config.get("target_url", {})
        # self.host=self.request_config.get("target_host", {})
        service=self.request_config.get("target_service", {})
        headers = self.request_config.get("headers", {})
        data = self.request_config.get("data", {})

        self.client.post(f"{target_url}", json=data, headers=headers,name=service)