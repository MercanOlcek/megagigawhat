from math import isfinite


def transfer_suresi(tb: float, mbit: float) -> str:
    """Ondalık TB ve Mbit/s değerlerinden ideal aktarım süresini hesaplar."""
    if not isfinite(tb) or not isfinite(mbit) or tb < 0 or mbit <= 0:
        raise ValueError("Boyut negatif olamaz, hız 0'dan büyük olmalı.")

    saniye = round(tb * 8_000_000 / mbit)
    gun, saniye = divmod(saniye, 86400)
    saat, saniye = divmod(saniye, 3600)
    dakika, saniye = divmod(saniye, 60)

    return f"{gun} gün {saat} saat {dakika} dakika {saniye} saniye"
