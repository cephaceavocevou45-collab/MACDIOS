from django.test import SimpleTestCase

from config.urls import routes_documentation_api


class DocumentationRoutesSecurityTests(SimpleTestCase):
    def test_documentation_routes_are_disabled_in_production(self):
        self.assertEqual(routes_documentation_api(est_production=True), [])

    def test_documentation_routes_remain_available_outside_production(self):
        routes = routes_documentation_api(est_production=False)
        self.assertEqual(
            [route.name for route in routes],
            ["schema", "swagger-ui", "redoc"],
        )
