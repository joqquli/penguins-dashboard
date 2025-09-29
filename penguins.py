# Kurssitehtävä 2 - Oma dashboard
# Streamlit dashboard -pohja (pandas + matplotlib)
# Datan rakenne, tilastolliset tunnusluvut numeerisista muuttujista ja erilaiset graafit

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Pingviinit-dashboard", layout="wide")

st.title("Pingviinit -data dashboard (Streamlit + pandas + matplotlib)")
st.write(
    "Käytössä on Seabornin pingviini-datasetti. "
    "Voit suodattaa näkyviin haluamasi lajit, tarkastella datan rakennetta, "
    "tilastollisia tunnuslukuja ja piirtää useita erilaisia graafeja."
)

# --- SIVUPALKKI: datan lataus ---
st.sidebar.header("Asetukset")
default_url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"
data_url = st.sidebar.text_input("CSV-URL", value=default_url)

@st.cache_data(show_spinner=False)
def load_data(url: str) -> pd.DataFrame:
    return pd.read_csv(url)

df = None
error_msg = None
if data_url:
    try:
        df = load_data(data_url)
    except Exception as e:
        error_msg = str(e)

if error_msg:
    st.error(f"Virhe datan latauksessa: {error_msg}")

if df is not None:
    # --- Laji-suodatin (vaikuttaa kaikkeen alla) ---
    st.subheader("Suodatus")
    all_species = df["species"].dropna().unique().tolist()
    all_species.sort()
    selected_species = st.multiselect(
        "Valitse lajit, jotka näytetään",
        options=all_species,
        default=all_species
    )

    if selected_species:
        filtered_df = df[df["species"].isin(selected_species)].copy()
    else:
        # Jos käyttäjä poistaa kaikki valinnat, näytetään tyhjä (mutta käsitellään nätisti)
        filtered_df = df.iloc[0:0].copy()

    # --- Datan rakenne ---
    st.subheader("Datan rakenne")
    c1, c2 = st.columns([2, 1], vertical_alignment="top")
    with c1:
        st.dataframe(filtered_df)  # koko suodatettu data
    with c2:
        st.write("**Muoto (rivit, sarakkeet):**", filtered_df.shape)
        st.write("**Sarakkeet & tyypit:**")
        st.write(filtered_df.dtypes.astype(str))
        st.write("**Puuttuvia arvoja / sarake:**")
        st.write(filtered_df.isna().sum())

    # --- Tilastolliset tunnusluvut ---
    st.subheader("Tilastolliset tunnusluvut (numeeriset sarakkeet)")
    num_cols = filtered_df.select_dtypes(include="number").columns.tolist()
    cat_cols = filtered_df.select_dtypes(exclude="number").columns.tolist()

    if num_cols:
        st.dataframe(filtered_df[num_cols].describe().T)
    else:
        st.info("Ei numeerisia sarakkeita näytettäväksi.")

    # --- Graafit ---
    st.subheader("Graafit (matplotlib)")
    tab1, tab2, tab3 = st.tabs(["Histogrammi", "Boxplot (ryhmittely)", "Hajontakuvio"])

    # Histogrammi
    with tab1:
        if num_cols and not filtered_df.empty:
            col = st.selectbox("Valitse numeerinen sarake", num_cols, key="hist_col")
            bins = st.slider("Luokkien määrä (bins)", 5, 100, 30)
            fig, ax = plt.subplots()
            filtered_df[col].dropna().plot(kind="hist", bins=bins, ax=ax)
            ax.set_xlabel(col)
            ax.set_title(f"Histogrammi: {col}")
            st.pyplot(fig)
        else:
            st.info("Valitse ainakin yksi laji tai varmista, että numeerisia sarakkeita on.")

    # Boxplot (ryhmittely valittavan kategorian mukaan)
    with tab2:
        # Tarjotaan muutama järkevä kategoriasarake pingviinidatasta
        group_candidates = [c for c in ["species", "island", "sex"] if c in cat_cols]
        if num_cols and group_candidates and not filtered_df.empty:
            col = st.selectbox("Valitse numeerinen sarake", num_cols, key="box_col")
            by = st.selectbox("Ryhmittele sarakkeen mukaan", group_candidates, key="box_by")
            # Valmistele data ryhmittelyyn
            grouped = list(filtered_df.groupby(by))
            if grouped:
                data = [grp[col].dropna().values for _, grp in grouped]
                labels = [str(g) for g, _ in grouped]
                fig, ax = plt.subplots()
                ax.boxplot(data, labels=labels, vert=True, showmeans=True)
                ax.set_title(f"Boxplot: {col} ryhmiteltynä {by}")
                plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
                st.pyplot(fig)
            else:
                st.info("Valinnalla ei löytynyt ryhmiä.")
        else:
            st.info("Tarvitaan vähintään yksi numeerinen sarake ja ryhmittelyyn sopiva kategoriasarake.")

    # Hajontakuvio
    with tab3:
        if len(num_cols) >= 2 and not filtered_df.empty:
            x = st.selectbox("X-akseli", num_cols, key="scatter_x")
            y = st.selectbox("Y-akseli", [c for c in num_cols if c != x], key="scatter_y")
            fig, ax = plt.subplots()
            ax.scatter(filtered_df[x], filtered_df[y])
            ax.set_xlabel(x)
            ax.set_ylabel(y)
            ax.set_title(f"Hajontakuvio: {x} vs {y}")
            st.pyplot(fig)
        else:
            st.info("Tarvitaan vähintään kaksi numeerista saraketta ja ei-tyhjä suodatettu data.")

    st.divider()
    st.caption(f"**Datalähde:** {data_url}")
else:
    st.info("Syötä CSV-URL sivupalkkiin aloittaaksesi.")
