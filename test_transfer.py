import unittest

from transfer import transfer_suresi


class TransferTest(unittest.TestCase):
    def test_sureler(self):
        for tb, hiz, sonuc in [
            (1, 100, "0 gün 22 saat 13 dakika 20 saniye"),
            (0, 10, "0 gün 0 saat 0 dakika 0 saniye"),
            (1.08, 100, "1 gün 0 saat 0 dakika 0 saniye"),
            (0.001, 300, "0 gün 0 saat 0 dakika 27 saniye"),
        ]:
            with self.subTest(tb=tb, hiz=hiz):
                self.assertEqual(transfer_suresi(tb, hiz), sonuc)

    def test_gecersiz_girdi(self):
        for tb, hiz in [(-1, 100), (1, 0), (1, -1)]:
            with self.assertRaises(ValueError):
                transfer_suresi(tb, hiz)
