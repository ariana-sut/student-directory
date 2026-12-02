from django.test import TestCase


class StudentsApiTests(TestCase):
    def test_list_returns_json(self):
        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("items", response.json())

    def test_post_to_list_not_allowed(self):
        response = self.client.post("/api/students/")
        self.assertEqual(response.status_code, 405)

    def test_health_returns_ok(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
