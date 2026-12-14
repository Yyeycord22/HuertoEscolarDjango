from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Cultivo


class CuentaTests(TestCase):
    def test_registro_crea_usuario(self):
        response = self.client.post(reverse("cultivos:registro"), {
            "username": "estudiante1",
            "password1": "Clave-fuerte-2026",
            "password2": "Clave-fuerte-2026",
        })
        self.assertRedirects(response, reverse("cultivos:login"))
        self.assertTrue(User.objects.filter(username="estudiante1").exists())

    def test_login_y_logout(self):
        User.objects.create_user(username="ana", password="Clave-fuerte-2026")
        response = self.client.post(reverse("cultivos:login"), {
            "username": "ana", "password": "Clave-fuerte-2026",
        })
        self.assertRedirects(response, reverse("cultivos:list"))
        response = self.client.post(reverse("cultivos:logout"))
        self.assertRedirects(response, reverse("cultivos:login"))
        self.assertNotIn("_auth_user_id", self.client.session)


class PrivacidadCultivosTests(TestCase):
    def setUp(self):
        self.ana = User.objects.create_user(username="ana", password="Clave-fuerte-2026")
        self.luis = User.objects.create_user(username="luis", password="Clave-fuerte-2026")
        self.cultivo_ana = Cultivo.objects.create(
            usuario=self.ana, nombre="Tomate", tipo="Hortaliza",
            fecha_siembra="2026-12-01",
        )
        self.client.login(username="luis", password="Clave-fuerte-2026")

    def test_lista_muestra_solo_cultivos_del_usuario(self):
        response = self.client.get(reverse("cultivos:list"))
        self.assertContains(response, "Aún no tienes cultivos")
        self.assertNotContains(response, "Tomate")

    def test_crear_asigna_el_usuario_actual(self):
        response = self.client.post(reverse("cultivos:create"), {
            "nombre": "Mi cultivo", "tipo": "Fruta",
            "fecha_siembra": "2026-12-02", "observaciones": "",
        })
        self.assertRedirects(response, reverse("cultivos:list"))
        cultivo = Cultivo.objects.get(nombre="Mi cultivo")
        self.assertEqual(cultivo.usuario, self.luis)

    def test_no_puede_editar_cultivo_de_otro_usuario(self):
        response = self.client.get(reverse("cultivos:update", args=[self.cultivo_ana.pk]))
        self.assertEqual(response.status_code, 404)

    def test_no_puede_eliminar_cultivo_de_otro_usuario(self):
        response = self.client.post(reverse("cultivos:delete", args=[self.cultivo_ana.pk]))
        self.assertEqual(response.status_code, 404)

    def test_anonimo_es_redirigido_al_login(self):
        self.client.logout()
        response = self.client.get(reverse("cultivos:list"))
        self.assertRedirects(response, f"{reverse('cultivos:login')}?next={reverse('cultivos:list')}")
