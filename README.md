# Kurssitehtävä 2 – Oma dashboard

Tämä on Oulun ammattikorkeakoulun kurssitehtävä, jossa toteutetaan oma dashboard Streamlit-kirjaston avulla.  
Dashboard hyödyntää myös pandas- ja matplotlib-kirjastoja datan käsittelyyn ja visualisointiin.

## Sovelluksen sisältö

Dashboardissa on toteutettu seuraavat asiat:

- **Datan rakenne:** näytetään ladatun datasetin taulukko, sarakkeet ja niiden tietotyypit sekä puuttuvien arvojen määrä.  
- **Tilastolliset tunnusluvut:** numeerisista sarakkeista lasketaan keskiarvo, keskihajonta, minimi, maksimi ja kvartiilit.  
- **Suodatus:** käyttäjä voi valita, mitkä pingviinilajit näytetään (Adelie, Chinstrap, Gentoo).  
- **Graafit:**  
  - Histogrammi (yksi numeerinen sarake, esim. siiven pituus)  
  - Boxplot (numeerinen sarake ryhmiteltynä kategorian mukaan, esim. laji)  
  - Hajontakuvio (kahden numeerisen sarakkeen välinen riippuvuus)

## Käytetty data

Projektissa käytetään **Seabornin pingviini-datasettiä**, joka sisältää kolmen pingviinilajin (Adelie, Chinstrap, Gentoo) mittaustietoja, kuten nokan pituuden, nokan syvyyden, räpylän pituuden ja painon.  

Datan lähde:  
[Seaborn-datasetit GitHubissa](https://github.com/mwaskom/seaborn-data/blob/master/penguins.csv)  

Suora CSV-linkki (luetaan Pandasiin):  https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv

## Asennus ja käyttö

1. Kloonaa tämä repository:  
    ```bash
    git clone https://github.com/joqquli/penguins-dashboard.git
    cd penguins-dashboard
    ```

2. Luo virtuaaliympäristö (suositeltu tapa):  
    ```bash
    python -m venv venv
    venv\Scripts\activate      # Windows
    source venv/bin/activate   # macOS / Linux
    ```

3. Asenna tarvittavat kirjastot:  
    ```bash
    pip install -r requirements.txt
    ```

4. Käynnistä sovellus:  
    ```bash
    streamlit run penguins.py
    ```

5. Avaa selainosoite, jonka Streamlit tulostaa (yleensä http://localhost:8501).
