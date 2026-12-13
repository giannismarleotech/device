# DE-VICE · Device Build

Nederlandstalige website van Device Build BV in Olsene (Zulte). De uitvoer is statisch en wordt door Cloudflare Pages uit de branch main gepubliceerd. Er is geen database of serverproces nodig.

## Lokaal

Gebruik Python 3.10 of hoger. De build gebruikt alleen de standaardbibliotheek.

```sh
python3 build.py
python3 -m http.server 8080 --directory public
```

Open http://localhost:8080/. De omgevingsvariabele SITE_HOST bevat de hostnaam zonder protocol voor de sitemap, canonieke adressen en linkvoorbeelden.

## Inhoud

- content.py groepeert de foto's, beschrijvingen en diensten. De groepsindeling berust op de aangeleverde fotoreeksen. De reeks voor grondwerken toont meerdere werven.
- alt.json en sizes.json geven per fotonummer de omschrijving en de bronafmetingen.
- public/beeld bevat 146 WebP-foto’s en 129 kleinere varianten voor het overzicht. De oorspronkelijke bestandsnummers blijven herkenbaar.
- build.py genereert de pagina's, het logo, de favicon, robots.txt en de sitemap. De css, het gedrag en de lokaal gehoste lettertypes staan in public/assets.
- legal.py bevat de privacytekst, het cookiebeleid en de algemene voorwaarden voor het gebruik van de website.
- Het contactformulier bereidt een e-mail voor in de mailapp. De website slaat niets van het formulier op. Wanneer de mailapp niet opent, kan de bezoeker de tekst kopiëren.

## Voorbeeldwebsite

De deelbare preview staat op noindex in het HTML-sjabloon en in public/_headers. Verwijder deze twee instructies bij een definitieve lancering na controle van gegevens, beeldgebruik en voorwaarden door Device Build. Pas SITE_HOST aan op het definitieve domein. Controleer dan ook de werking van de mailbox.

## Bronnen

- [KBO van De-Vice Build](https://kbopub.economie.fgov.be/kbopub/toonvestigingps.html?ondernemingsnummer=560690088)
- [Bedrijfsfiche](https://www.goudengids.be/bedrijf/Zulte/L11517504/De-Vice+Build/)
- [De-Vice op Facebook](https://www.facebook.com/profile.php?id=100063964268485)
- [Orangerie Lalysse](https://www.uitvaartverzorgingvandenabeele.be/index.php/orangerie-lalysse)
- [Aula Amaru](https://www.uitvaartverzorgingvandenabeele.be/index.php/aula-amaru)
- [Klantreactie over Aula Akala](https://www.uitvaartverzorgingvandenabeele.be/index.php/goededoelen)

Gebruik van projectfoto’s en merktekens door derden is niet vrijgegeven. De lettertypes behouden hun bijgevoegde licenties.
