import streamlit as st

def main():
    # Nastavení vzhledu stránky
    st.set_page_config(page_title="Hodnocení filmů", page_icon="🎬")
    
    st.title("🎬 Hodnotící nástroj filmů")
    st.write("Vítejte! Tento nástroj vám pomůže objektivně zhodnotit film.")

    # Vstup pro název filmu
    nazev_filmu = st.text_input("Zadejte název hodnoceného filmu:", placeholder="Např. Duna: Část druhá")

    st.divider() # Vizuální oddělovač (čára)

    st.subheader("KROK 1: Seřaďte kritéria")
    st.write("Naklikejte si do pole níže všechna kritéria v pořadí **od nejdůležitějšího po nejméně důležité**.")
    
    kriteria_seznam = ["Příběh", "Herecké obsazení a výkony", "Audiovizuál", "Zábavnost a tempo", "Emoce"]
    vahy = [0.35, 0.25, 0.20, 0.15, 0.05]

    # Výběrové pole, které si pamatuje pořadí naklikání
    vybrane_poradi = st.multiselect(
        "Vyberte 5 kritérií (první vybrané = 1. místo):",
        options=kriteria_seznam,
        default=[]
    )

    # Nástroj pustí uživatele dál, až když vybere všech 5
    if len(vybrane_poradi) == 5:
        st.success("✅ Kritéria úspěšně seřazena!")
        
        st.divider()
        st.subheader("KROK 2: Ohodnoťte film")
        st.write("Pomocí posuvníků udělte body (1 = nejhorší, 10 = nejlepší).")

        celkove_skore = 0.0
        udelene_body = {}

        # Generování posuvníků podle vybraného pořadí
        for i, kriterium in enumerate(vybrane_poradi):
            vaha = vahy[i]
            # Vytvoření posuvníku (slideru) pro každé kritérium
            hodnoceni = st.slider(
                f"{i+1}. místo: {kriterium} (váha {int(vaha*100)} %)", 
                min_value=1.0, max_value=10.0, value=5.0, step=0.5
            )
            udelene_body[kriterium] = hodnoceni
            celkove_skore += hodnoceni * vaha

        procenta = celkove_skore * 10

        st.divider()
        st.subheader("📊 VÝSLEDEK HODNOCENÍ")
        
        # Zobrazení výsledků ve velkých číslech (Streamlit metriky)
        col1, col2 = st.columns(2)
        col1.metric("Celkový vážený průměr", f"{celkove_skore:.2f} / 10")
        col2.metric("Film se vám líbil na", f"{procenta:.0f} %")

        # Příprava textu pro stažení
        if nazev_filmu:
            jmeno_pro_soubor = nazev_filmu
        else:
            jmeno_pro_soubor = "Neznamy_film"
            
        vysledek_text = f"🎬 HODNOCENÍ FILMU: {jmeno_pro_soubor.upper()}\n"
        vysledek_text += "="*40 + "\n"
        for i, kriterium in enumerate(vybrane_poradi):
            vysledek_text += f"{i+1}. {kriterium}: {udelene_body[kriterium]} / 10\n"
        vysledek_text += f"\nCelkový průměr: {celkove_skore:.2f} / 10 ({procenta:.0f} %)\n"

        # Tlačítko pro stažení souboru (na webu nemůžeme jen tak ukládat lidem soubory na disk)
        st.download_button(
            label="💾 Stáhnout hodnocení jako textový soubor",
            data=vysledek_text,
            file_name=f"{jmeno_pro_soubor.replace(' ', '_')}_hodnoceni.txt",
            mime="text/plain"
        )
            
    elif len(vybrane_poradi) > 0:
        st.warning(f"Zatím jste vybrali {len(vybrane_poradi)} kritérií. Musíte vybrat všech 5.")

if __name__ == "__main__":
    main()