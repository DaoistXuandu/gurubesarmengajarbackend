from django.test import TestCase

class DashboardViewTest(TestCase):

    def test_dashboard_returns_hello_world(self):
        response = self.client.get('/dashboard/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "message": "Hello World"
        })
