import unittest

import main


class LocalFilterTests(unittest.TestCase):
    def test_accepts_minas_gerais(self):
        item = {"unidadeOrgao": {"ufSigla": "MG", "municipioNome": "Belo Horizonte"}}
        self.assertTrue(main.corresponde_local(item))

    def test_rejects_other_state(self):
        item = {"unidadeOrgao": {"ufSigla": "SP", "municipioNome": "São Paulo"}}
        self.assertFalse(main.corresponde_local(item))

    def test_accepts_configured_municipality(self):
        old_filter = main.MUNICIPIOS_FILTRO
        main.MUNICIPIOS_FILTRO = "Belo Horizonte"
        try:
            item = {"unidadeOrgao": {"ufSigla": "MG", "municipioNome": "Belo Horizonte"}}
            self.assertTrue(main.corresponde_local(item))
        finally:
            main.MUNICIPIOS_FILTRO = old_filter


if __name__ == "__main__":
    unittest.main()
