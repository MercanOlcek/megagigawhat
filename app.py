from pathlib import Path

import streamlit as st

from transfer import transfer_suresi


def main() -> None:
    st.set_page_config(page_title="megagigahwat", page_icon="⏱️")
    st.html(Path(__file__).with_name("style.css").read_text(encoding="utf-8"))
    st.title("megagigahwat")
    st.write("Dosya boyutunu ve bağlantı hızını gir. Sonuç otomatik güncellenir.")

    boyut, hiz = st.columns(2)
    tb = boyut.number_input(
        "Veri boyutu (TB)", min_value=0.0, value=1.0, step=0.1, format="%.3f"
    )
    mbit = hiz.number_input(
        "Bağlantı hızı (Mbit/s)", min_value=0.0, value=100.0, step=10.0
    )

    try:
        sure = transfer_suresi(tb, mbit)
    except ValueError as hata:
        st.warning(str(hata))
        return

    st.html(f"""
        <section class="sonuc" aria-live="polite">
            <div>Tahmini transfer süresi</div>
            <strong>{sure}</strong>
        </section>
    """)

if __name__ == "__main__":
    main()
