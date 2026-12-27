/* =====================================================================
   CUNUMA – ALLE DATEN AN EINER STELLE
   Hier trägst du Firmendaten, Preise, Versand und Sicherheitsangaben ein.
   Alles, was mit "EINTRAGEN" beginnt, ist noch offen: Besucher sehen "folgt vor Verkaufsstart".
   Deine offenen Punkte siehst du, wenn du die Seite mit ?check=1 am Ende öffnest.
   Bearbeiten geht auch am iPhone: GitHub → Datei öffnen → Stift-Symbol.
   ===================================================================== */
window.CUNUMA = {

  /* Shop geöffnet? Erst auf true stellen, wenn das Gewerbe angemeldet ist
     und der Startklar-Check nichts mehr meldet. Bis dahin ist Bestellen gesperrt. */
  shopOpen: false,

  /* Startklar-Check: Punkte ohne eigenes Feld hier abhaken (true = erledigt).
     Erst wenn der Check leer ist und das Gewerbe angemeldet ist, shopOpen auf true. */
  startklar: {
    endstopfenFotos: false,   // eigene Fotos statt vorläufiger Bilder, Lizenz der Druckmodelle geprüft
    rechtstexte: false,       // AGB + Datenschutz aus Rechtstexte-Dienst eingesetzt
    widerrufServer: false,    // "Vertrag widerrufen" mit Server für Eingangsbestätigung aktiv
    gewerbe: false            // Gewerbe angemeldet
  },

  firma: {
    marke: 'CUNUMA',
    inhaber: 'Dominik Böhm',
    strasse: 'EINTRAGEN Straße und Hausnummer',
    plzOrt: '91080 Uttenreuth',
    land: 'Deutschland',
    email: 'EINTRAGEN E-Mail',
    telefon: '',                       // leer lassen = wird nicht angezeigt
    ustId: '',                         // USt-IdNr., falls vorhanden
    kleinunternehmer: false            // false = Preise inkl. 19 % MwSt.
  },

  zahlung: {
    art: 'Vorkasse per Überweisung',
    kontoinhaber: 'Dominik Böhm',
    iban: 'EINTRAGEN IBAN',
    bic: '',
    bank: 'EINTRAGEN Bank',
    frist: 7,                          // Tage bis zur Zahlung

    /* ZAHLUNGSARTEN – eine Zahlungsart erscheint im Warenkorb erst, wenn sie hier eingerichtet ist.
       Alle Werte hier sind ÖFFENTLICH (keine Passwörter, keine geheimen Schlüssel eintragen!). */
    methoden: {
      vorkasse: true,                  // Überweisung: braucht IBAN und Bank oben

      paypal: {
        // PayPal-Geschäftskonto → developer.paypal.com → Apps & Credentials → Live → „Client ID“ (öffentlich).
        // Deckt ab: PayPal, Kreditkarte/Debitkarte, Lastschrift und „Später bezahlen“ (je nach PayPal-Freigabe).
        clientId: ''
      },

      stripe: {
        // Stripe-Konto → Payment Links: pro Produkt und Freilaufkörper einen Link anlegen
        // (Lieferadresse abfragen: an; Erfolgsseite: https://8s7wnktjyv-blip.github.io/cunuma-bike-parts/danke.html?bezahlt=stripe).
        // Deckt ab: Kreditkarte, Apple Pay, Google Pay, Klarna, SEPA-Lastschrift (im Stripe-Dashboard einschalten).
        // Links unten beim Produkt unter  stripe: { 'SRAM XDR': 'https://buy.stripe.com/...' }  eintragen.
        aktiv: false
      }
    }
  },

  versand: {
    land: 'Deutschland',
    dienst: 'DHL',
    laufradFrei: true,                 // Laufradsätze versandkostenfrei
    kleinteilePreis: 2.49,             // Versand nur Kleinteile (brutto) – Großbrief Deutsche Post (2,35 € Porto ab 2027)
    kleinteileDienst: 'Deutsche Post Großbrief',
    frei_ab: 50,                       // ab diesem Warenwert versandkostenfrei
    lieferzeit: 'EINTRAGEN Lieferzeit, z. B. 3–5 Werktage nach Zahlungseingang'
  },

  /* Produktbilder liegen lokal in assets/img/. Nur falls sie je auf einem
     anderen Server liegen: hier die Basis-URL eintragen, sonst ''. */
  produktBildQuelle: '',

  produkte: [
    {
      id: 'cunuma-g50', name: 'CUNUMA CG50 Laufradsatz', bereich: 'gravel', preis: 790.00,
      status: 'lieferbar',             // lieferbar | bald | ausverkauft
      bestand: 2,
      stripe: { 'SRAM XDR': '', 'Shimano Micro Spline': '', 'Shimano HG': '' },  // Stripe-Payment-Links je Freilaufkörper
      kurz: '28 Zoll. 50 Millimeter. 36 Zähne.',
      text: 'Der CG50 ist das erste Laufrad von CUNUMA: Carbonfelge mit 50 Millimetern Höhe, 30 Millimetern Maulweite und 36 Millimetern Außenbreite, 24 Speichen und ein 36T-Ratchet-Freilauf – für Gravel, für lange Tage und für Untergründe, die sich ändern.',
      ansicht360: true, /* drehbares 3D-Modell auf der Produktseite */
      bilder: ['g50.jpg', 'cg50-hinterrad.jpg', 'cg50-vorderrad.jpg', 'g50-naben.jpg'],
      bildAlt: ['CUNUMA CG50 Laufradsatz, Vorder- und Hinterrad', 'CUNUMA CG50 Hinterrad mit Schriftzug',
                'CUNUMA CG50 Vorderrad mit Schriftzug', 'CUNUMA Naben vorne und hinten mit 36T-Ratchet-Freilauf'],
      optionen: { titel: 'Freilaufkörper', werte: ['SRAM XDR', 'Shimano Micro Spline', 'Shimano HG'] },
      daten: [
        ['Laufradgröße', '28 Zoll (700C)'], ['Felgenhöhe', '50 mm'], ['Maulweite innen', '30 mm'],
        ['Außenbreite', '36 mm'], ['Reifenbreite', '40–65 mm'], ['Speichen', '24 je Laufrad'], ['Gewicht Satz', '1.410 g (Herstellerangabe)'],
        ['Freilauf', '36T Ratchet'], ['Freilaufkörper', 'XDR / Micro Spline / HG'], ['Felge', 'Carbon'], ['Bremse', 'nur Scheibenbremse'],
        ['Achsen', 'Steckachse 12×100 mm vorne / 12×142 mm hinten'],
        ['Bremsscheibenaufnahme', 'Center Lock'],
        ['Speichen und Nippel', 'EINTRAGEN Speichentyp, Nippeltyp und Material'],
        ['Felgenband', 'EINTRAGEN Felgenband montiert ja/nein']
      ],
      lieferumfang: ['Laufrad vorne und hinten', 'gewählter Freilaufkörper', 'deutsche Anleitung und Prüfprotokoll mit Seriennummer'],
      sicherheit: {
        systemgewicht: 'EINTRAGEN max. Systemgewicht in kg (Prüfbericht Felge)',
        reifendruck: 'EINTRAGEN max. Reifendruck in bar (Prüfbericht Felge)',
        reifenbreite: '40–65 mm',
        tubeless: 'ja (Tubeless-ready, Ventile nicht im Lieferumfang)',
        hinweis: 'Nur für Scheibenbremsen. Vor der ersten Fahrt die Anleitung lesen; Reifendruck und Systemgewicht nicht überschreiten.'
      }
    },
    {
      id: 'cunuma-road', name: 'CUNUMA CR50 Laufradsatz', bereich: 'road', preis: 650.00,
      status: 'lieferbar', kurz: '50 Millimeter. 1.350 Gramm. 36 Zähne.',
      text: 'Der CR50 ist der Rennrad-Laufradsatz von CUNUMA: Carbonfelge mit 50 Millimetern Höhe und 30 Millimetern Außenbreite, 1.350 Gramm leicht, mit 36T-Ratchet-Naben.',
      bilder: ['g50.jpg', 'cg50-hinterrad.jpg', 'cg50-vorderrad.jpg', 'g50-naben.jpg'],
      bildAlt: ['Abbildung zeigt CG50: Laufradsatz, Vorder- und Hinterrad', 'Abbildung zeigt CG50: Hinterrad mit Schriftzug',
                'Abbildung zeigt CG50: Vorderrad mit Schriftzug', 'Abbildung zeigt CG50: Naben vorne und hinten mit 36T-Ratchet-Freilauf'],
      bildHinweis: 'Abbildung zeigt CG50',
      /* Freilauf-Varianten technisch vorbereitet, aber noch nicht bestaetigt:
         bestaetigt erst auf true setzen, wenn die Varianten feststehen.
         Solange ist der CR50 nicht in den Warenkorb legbar ("Variante folgt"). */
      optionen: { titel: 'Freilaufkörper', werte: ['SRAM XDR', 'Shimano Micro Spline', 'Shimano HG'], bestaetigt: false },
      daten: [
        ['Felgenhöhe', '50 mm'], ['Außenbreite', '30 mm'], ['Gewicht Satz', '1.350 g (Herstellerangabe)'],
        ['Naben', '36T Ratchet'], ['Felge', 'Carbon'],
        ['Maulweite innen', 'EINTRAGEN Maulweite innen'],
        ['Reifenbreite', 'EINTRAGEN empfohlene Reifenbreite'],
        ['Achsen', 'EINTRAGEN Achsen vorne/hinten'],
        ['Bremsscheibenaufnahme', 'EINTRAGEN Center Lock oder 6-Loch']
      ],
      lieferumfang: ['Laufrad vorne und hinten', 'gewählter Freilaufkörper (Variante folgt)', 'deutsche Anleitung und Prüfprotokoll mit Seriennummer'],
      sicherheit: {
        systemgewicht: 'EINTRAGEN max. Systemgewicht in kg (Prüfbericht Felge)',
        reifendruck: 'EINTRAGEN max. Reifendruck in bar (Prüfbericht Felge)',
        reifenbreite: 'EINTRAGEN empfohlene Reifenbreite',
        tubeless: 'EINTRAGEN Tubeless-ready ja/nein',
        hinweis: 'Vor der ersten Fahrt die Anleitung lesen; Reifendruck und Systemgewicht nicht überschreiten.'
      }
    },
    {
      id: 'cunuma-endstopfen-light', name: 'Lenkerendstopfen Light (Paar)', bereich: 'teile', preis: 8.99,
      status: 'lieferbar', kurz: 'Geschlitzt und besonders leicht, aus dem 3D-Drucker.',
      text: 'Leichte Lenkerendstopfen mit geschlitztem Klemmkörper für Rennrad- und Gravellenker, gefertigt im eigenen 3D-Druck. Jedes Modell vor dem Verkauf auf festen Sitz geprüft.',
      bilder: ['endstopfen-light.jpg'], bildAlt: ['Lenkerendstopfen Light, Paar'], daten: [['Material', 'EINTRAGEN Material'], ['Gewicht', 'EINTRAGEN g je Paar'], ['Passend für', 'EINTRAGEN Lenker-Innendurchmesser']]
    },
    {
      id: 'cunuma-endstopfen-grip', name: 'Lenkerendstopfen Cap (Paar)', bereich: 'teile', preis: 8.99,
      status: 'lieferbar', kurz: 'Geschlossene Kappe mit Klemmlamellen, aus dem 3D-Drucker.',
      text: 'Geschlossene Lenkerendkappe mit Klemmlamellen für festen Halt in Rennrad- und Gravellenkern, gefertigt im eigenen 3D-Druck. Jedes Modell vor dem Verkauf auf festen Sitz geprüft.',
      bilder: ['endstopfen-grip.jpg'], bildAlt: ['Lenkerendstopfen Cap, Paar'], daten: [['Material', 'EINTRAGEN Material'], ['Gewicht', 'EINTRAGEN g je Paar'], ['Passend für', 'EINTRAGEN Lenker-Innendurchmesser']]
    },
    {
      id: 'cunuma-decals-ral', name: 'Felgen-Decals in Wunschfarbe (RAL)', bereich: 'teile', preis: 34.99,
      status: 'lieferbar', kurz: 'CUNUMA-Schriftzüge für einen Laufradsatz, in deiner RAL-Farbe.',
      text: 'Decal-Satz für einen kompletten Laufradsatz: vier CUNUMA-Schriftzüge, zwei je Felge, passend für 50 mm Felgenhöhe. Du gibst die RAL-Farbe an, wir fertigen den Satz für dich an.',
      eingabe: { titel: 'RAL-Farbe', platzhalter: 'z. B. RAL 3020 Verkehrsrot', muster: '^RAL\\s?\\d{4}', fehler: 'Bitte eine RAL-Nummer angeben, z. B. RAL 3020.' },
      massanfertigung: true,           // nach Kundenwunsch → kein Widerrufsrecht (§ 312g Abs. 2 Nr. 1 BGB)
      bilder: [], daten: [['Inhalt', '4 Schriftzüge (2 je Felge)'], ['Passend für', 'Felgen mit 50 mm Höhe, z. B. CUNUMA CG50'], ['Farbe', 'nach RAL-Wunsch'], ['Material', 'EINTRAGEN Material'], ['Anfertigung', 'EINTRAGEN Werktage']]
    },
    {
      id: 'cunuma-flaschenhalter', name: 'Flaschenhalter', bereich: 'teile', preis: 19.99,
      status: 'bald', kurz: 'Dezent, leicht, aus dem 3D-Drucker.',
      text: 'Flaschenhalter aus technischem Kunststoff, im eigenen 3D-Druck gefertigt. Vor dem Verkauf unter Vibration und Wärme geprüft.',
      bilder: [], daten: [['Material', 'EINTRAGEN Material'], ['Gewicht', 'EINTRAGEN g'], ['Flaschen', 'Standard-Trinkflaschen 74 mm']]
    }
  ]
};
