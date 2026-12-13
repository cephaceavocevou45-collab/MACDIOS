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

    def test_webhook_rejette_un_corps_utf8_invalide_sans_erreur_serveur(self):
        from django.test import override_settings
        from rest_framework.test import APIRequestFactory
        from commerce.views import webhook_fedapay

        factory = APIRequestFactory()
        request = factory.post(
            "/api/webhooks/fedapay/",
            data=b"\\xff",
            content_type="application/json",
            HTTP_X_FEDAPAY_SIGNATURE="t=1760000000,s=invalid",
        )
        with override_settings(FEDAPAY_WEBHOOK_SECRET="secret-de-test"):
            response = webhook_fedapay(request)
        self.assertEqual(response.status_code, 400)
