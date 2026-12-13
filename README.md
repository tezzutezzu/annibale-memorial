# Ricordi per Annibale — come si guarda

Questa cartella contiene una presentazione a schermo intero con tutti i
messaggi e le foto raccolti da Facebook.

**La presentazione è online qui:** https://tezzutezzu.github.io/annibale-memorial/

Se invece hai la cartella sul computer, si apre come spiegato sotto.

---

## 1. Aprire la presentazione

La presentazione ha bisogno di un piccolo "server" per funzionare: si fa con due
comandi da copiare e incollare. 

1. Apri **Terminale** (si trova in *Applicazioni → Utility → Terminale*).
2. Scrivi `cd ` (con uno spazio dopo) e poi **trascina la cartella dentro la
   finestra del Terminale**: il percorso si scrive da solo. Premi <kbd>Invio</kbd>.
3. Copia e incolla questa riga, poi premi <kbd>Invio</kbd>:

   ```
   python3 -m http.server 8899
   ```

   Comparirà una scritta tipo `Serving HTTP on ...`. Va bene: lascia la finestra
   aperta.
4. Apri il browser e vai a questo indirizzo:

   **http://localhost:8899/**

Si apre il frontespizio: il pulsante **Entra** porta ai ricordi. Quando hai
finito, torna nel Terminale e premi <kbd>Ctrl</kbd>+<kbd>C</kbd> per chiuderla.

> Se il Mac chiede di installare gli "strumenti da riga di comando", accetta e
> riprova: è una cosa normale, serve solo a far funzionare il comando qui sopra.

## 2. Come si usa

| tasto | cosa fa |
| --- | --- |
| <kbd>→</kbd> o <kbd>Spazio</kbd> | ricordo successivo |
| <kbd>←</kbd> | ricordo precedente |
| <kbd>Home</kbd> | torna al primo |
| <kbd>End</kbd> | vai all'ultimo |
| <kbd>⌘</kbd>+<kbd>K</kbd> | cerca un ricordo |

- I messaggi lunghi si scorrono con la rotella del mouse, dentro la loro colonna:
  la pagina intera non si muove mai.
- Se un ricordo non ha foto, il testo occupa tutto lo spazio.
- In alto a destra c'è il conteggio, ad esempio `12 / 248`.
- Lo sfondo chiaro ha un motivo statico di X pastello (`assets/x-pattern.svg`).

### Il frontespizio

Aprendo il sito si arriva al frontespizio (`index.html`): una pagina con una
fotografia di Annibale e un pensiero su di lui. Non è un ricordo e non entra nel
conteggio; il pulsante **Entra** porta ai ricordi (`ricordi.html`).

Il frontespizio è una pagina come le altre: si apre sempre, non solo alla prima
visita, e non lascia niente salvato nel browser. Per tornare al frontespizio da
qualunque altra pagina basta toccare il marchio **Per Annibale** in alto a
sinistra. I link ai singoli ricordi hanno la forma `ricordi.html#fb_...` e si
aprono direttamente sulla presentazione.

Il frontespizio condivide lo sfondo chiaro con motivo a X della presentazione.

Accanto al pensiero c'è una fotografia di Annibale durante un incontro
(`assets/home.jpg`, con una versione WebP più leggera). Su schermo stretto la foto
sta sopra il testo.

### Le foto di un ricordo

Se un ricordo contiene più foto, sotto l'immagine compaiono due frecce e il
conteggio **Foto 1 / 3**. Le frecce scorrono tutte le foto di quel ricordo;
quelle in fondo alla pagina continuano a cambiare ricordo.

Su smartphone e tablet puoi anche **scorrere il dito sulla foto**: verso sinistra
per la foto successiva, verso destra per la precedente. Il testo continua a
scorrere verticalmente nella propria area.

Nell'angolo in alto a sinistra di ogni foto c'è un piccolo segno a X, come il
motivo dello sfondo: i due nastri prendono due colori del motivo e restano
gli stessi per tutto il ricordo.

Puoi usare anche la tastiera: premi <kbd>Tab</kbd> per raggiungere le frecce
delle foto, poi <kbd>←</kbd> e <kbd>→</kbd> per sfogliarle. Fuori da questi
comandi, le frecce della tastiera continuano a cambiare ricordo.
Ogni volta che passi a un altro ricordo, viene mostrata la sua prima foto.
Con una sola foto, i comandi della galleria non compaiono.

### Cercare un ricordo

In alto a destra c'è la casella **Cerca**: basta scrivere una parola o un nome.
Si può cercare sia nel testo del messaggio sia nel nome di chi l'ha scritto, e
non serve scrivere tutto: `bollenti spiriti`, `pisasale`, `cosi` (trova anche
"così") funzionano. Sotto la casella compare un elenco con le frasi trovate:
cliccane una (o premi <kbd>↓</kbd> e <kbd>Invio</kbd>) e la presentazione salta a
quel ricordo.

### Mandare a qualcuno un ricordo preciso

Ogni ricordo ha il suo indirizzo. Guarda la barra degli indirizzi: è qualcosa
tipo

```
https://tezzutezzu.github.io/annibale-memorial/ricordi.html#fb_122107332044579405
```

L'indirizzo cambia da solo mentre scorri, quindi basta copiarlo per condividere
il ricordo che hai davanti. In alternativa clicca l'icona a forma di catena
accanto alla data: copia il link e compare la scritta *Link copiato*.

Chi apre quel link arriva direttamente a quel ricordo, e ricaricando la pagina
resta lì.

### I video

Nei pulsanti al centro dell'intestazione ci si sposta tra le sezioni:
**Ricordi** (la presentazione), **Video**, **Playlist** e **Crediti**, più
**Contribuisci anche tu**. Su uno schermo stretto questi pulsanti finiscono in un
menu che si apre dal pulsante in alto a destra, al posto del conteggio dei
ricordi; il menu si chiude con <kbd>Esc</kbd> o toccando fuori. La pagina dei video raccoglie gli interventi pubblici di
Annibale, divisi per periodo (Puglia / Bollenti Spiriti, Roma / Agenzia Italiana
per la Gioventù, Milano / Comune di Milano e altri interventi) e in ordine
cronologico quando la data è disponibile.

- Si clicca sull'immagine di un video e il video parte lì, dentro la pagina.
- Le immagini sono solo un'anteprima: i video veri si caricano solo quando li
  fai partire, così la pagina resta leggera.
- L'icona in alto a destra di ogni scheda apre lo stesso video su YouTube.
- Serve la connessione a internet: i video stanno su YouTube.

### La playlist

Il terzo pulsante dell'intestazione apre **Playlist**: la playlist Spotify
«Gli elefanti gentili», con i suoi undici brani nell'ordine originale. Si sceglie
un titolo dall'elenco e il brano si ascolta nel player a sinistra, senza cambiare
pagina; il collegamento sotto il player apre la playlist intera su Spotify.

- Il player è quello di Spotify: serve la connessione a internet.
- L'elenco si può scorrere mentre il player resta fermo, così il brano scelto
  resta sotto mano.
- I brani e i loro titoli si aggiornano modificando la playlist su Spotify: la
  pagina è una copia, non si collega da sola.

### I crediti

Il quarto pulsante dell'intestazione apre **Crediti**, la pagina con le persone
che hanno immaginato e costruito il sito: l'idea è di Mariella Stella e Danilo
Di Cuia, con i contributi di Alessandro Tartaglia, Andrea Di Benedetto e
Claudio De Leo.

Nella stessa pagina c'è l'invito a usare il sito non solo per ricordare
Annibale ma per continuare a imparare dalle sue esperienze: **Se hai un ricordo,
condividilo** apre direttamente il modulo per lasciare un pensiero.

## 3. Cosa c'è nella cartella

```
.pages.yml                ← cosa si può modificare dal CMS (vedi punto 8)
index.html                ← il frontespizio (è questa che si apre)
ricordi.html              ← la presentazione con tutti i ricordi
video.html                ← la pagina dei video
playlist.html             ← la playlist Spotify «Gli elefanti gentili»
credits.html              ← la pagina dei crediti
assets/site-theme.css     ← colori, caratteri e impaginazione del sito
assets/x-pattern.svg      ← il motivo a X dello sfondo
assets/menu.js            ← il menu delle sezioni su schermo stretto
assets/page-content.js    ← riempie le pagine con i testi di data/pages/
assets/home.jpg / .webp   ← la foto del frontespizio
data/pages/               ← i testi modificabili dal CMS (frontespizio, video,
                            playlist, crediti)
data/posts/               ← una scheda per ricordo: testo, autore, foto, ordine
data/posts.jsonl          ← generato da data/posts/ per il sito e gli strumenti
data/posts.csv            ← la stessa roba in forma di foglio di calcolo
data/media/               ← tutte le foto (una cartella per ricordo)
data/excluded.json        ← i post tolti di proposito (non devono tornare)
.github/workflows/        ← pubblicazione del sito da GitHub Actions
tools/                    ← gli strumenti di raccolta, importazione e build
```

`data/posts.jsonl`, `data/posts.csv` e `_site/` sono generati: non si
modificano a mano. Dopo un'importazione o una modifica presa da GitHub si
rigenerano con `python3 tools/build_posts_store.py`.

La cartella si può copiare dove vuoi (anche su una chiavetta), ma le pagine
devono restare dentro la cartella insieme a `data/`: se sposti `ricordi.html`
da sola, le foto non si trovano più.

Le altre cose stanno tutte in `tools/` (`import_console_dump.py`,
`import_thoughts.py`, `fbstore.py`, `remove_posts.py`, `audit_relevance.py`,
`audit_truncated.py`, `console/` e `requirements.txt`) e servono solo se un
giorno si vogliono raccogliere altri ricordi o importare i pensieri lasciati sul
sito: per guardare la presentazione non servono.

## 4. Se qualcosa non funziona

**La pagina è bianca o dice "Impossibile caricare data/posts.jsonl".**
Vuol dire che è stata aperta con un doppio clic sull'HTML invece che dal server.
Rifai il punto 1 e usa l'indirizzo `http://localhost:8899/...`.

**Nel Terminale c'è scritto `command not found: python3`.**
Manca Python. Apri il Terminale e scrivi `python3 --version`: se il Mac propone di
installare gli strumenti da riga di comando, accetta e riprova.

**La porta 8899 è già occupata.**
Vuol dire che il server è già acceso: apri direttamente l'indirizzo nel browser.
Se non funziona lo stesso, usa un altro numero, ad esempio
`python3 -m http.server 8900`, e cambia il numero anche nell'indirizzo.

**Alcune foto non si vedono.**
Le foto sono state salvate in `data/media/`. Se il file manca, quella foto non è
mai stata scaricata e ormai il collegamento a Facebook è scaduto: si può
recuperare solo rifacendo la raccolta (vedi sotto).

**I video o la playlist sono vuoti.**
Quelle pagine leggono gli elenchi da `data/pages/*.json`. Se i file non vengono
caricati — doppio clic sull'HTML invece che dal server, oppure server spento — gli
elenchi restano vuoti. Aprire il sito dal server (punto 1) e ricaricare.

**La pagina Ricordi dice «Impossibile caricare data/posts.jsonl».**
Il file generato manca o è vecchio. Dalla cartella del sito eseguire:

```
python3 tools/build_posts_store.py
```

Poi ricaricare. Serve anche dopo aver preso dal CMS una modifica ai ricordi.

**Ho cambiato un testo dal CMS ma il sito mostra ancora quello vecchio.**
Con la pubblicazione da GitHub Actions, il sito si aggiorna alla fine del
workflow (qualche minuto). Controllare la scheda **Actions** del repository; se
il workflow è fallito, il sito resta alla versione precedente.

**Il testo esce dallo schermo, o la pagina è tutta bianca e senza stile.**
Manca la connessione a internet. La pagina si apre, ma senza l'impaginazione che
arriva da internet il testo non sta nella colonna. Controlla la connessione e
ricarica con <kbd>Cmd</kbd>+<kbd>R</kbd>.

## 5. Lasciare un pensiero dal sito

Chi visita la presentazione può scrivere il proprio ricordo senza avere un
account: in alto, accanto a **Ricordi** e **Video**, c'è **Contribuisci anche tu**.
Il modulo si apre anche da un indirizzo diretto, `ricordi.html?pensiero=1`, che
porta ai ricordi con il modulo già aperto: è il link usato da **Se hai un
ricordo, condividilo** nella pagina dei crediti.

1. Si compila il modulo: nome, pensiero, una foto se si vuole, email
   facoltativa.
2. Il pensiero **non compare subito**: arriva a chi cura il sito, che lo legge e
   decide se pubblicarlo.
3. Una volta approvato, si esporta il foglio delle risposte da Tally e si importa
   dal Terminale:

   ```
   python3 tools/import_thoughts.py ~/Downloads/tally-export.csv
   ```

   Lo script aggiunge i pensieri in `data/posts/` (una scheda per ricordo),
   scarica le foto in `data/media/` e rigenera `data/posts.jsonl` e
   `data/posts.csv`. Se una risposta contiene più foto le importa tutte; le
   immagini già scaricate accanto al CSV (o in una cartella indicata con
   `--photo-dir`) hanno la precedenza sui link di Tally, che scadono.
   Rilanciare lo stesso file non crea doppioni, e con
   `--dry-run` si vede cosa succederebbe senza scrivere niente.
   L'email non viene mai salvata: resta solo in Tally.

### Preparare il modulo (una volta sola)

1. Creare un modulo gratuito su tally.so con cinque campi: **Nome o come vuoi
   firmarti** (obbligatorio), **Il tuo pensiero per Annibale** (obbligatorio),
   **Una foto** (facoltativa, un file), **La tua email** (facoltativa),
   **Consenso alla pubblicazione** (obbligatorio).
2. Nelle impostazioni del modulo: notifica via email a ogni risposta, tema scuro,
   “Prevent duplicate submissions”.
3. Copiare il link di incorporamento (Share → Embed) e incollarlo nella costante
   `FORM_URL` in fondo a `ricordi.html`, aggiungendo in coda
   `?hideTitle=1&transparentBackground=1&alignLeft=1`. Finché è vuota, il
   pulsante resta nascosto e nessun dato esce dal sito.
4. Se vuoi indicare un indirizzo a cui chiedere la rimozione di un pensiero,
   scrivilo in `THOUGHTS_CONTACT`, sempre in fondo a `ricordi.html`.

Per esportare solo i pensieri approvati: nel pannello Tally si scelgono le
risposte e si esporta il CSV (oppure si usa l'integrazione con Google Sheets e si
scarica il foglio). Le risposte restano sui server di Tally, che è un fornitore
europeo; se il CSV ha una colonna **Approvato**, lo script importa solo le righe
con “sì”.

## 6. Aggiungere altri ricordi (facoltativo, per chi se la sente)

Si fa in due passi.

1. **Raccogliere** dal browser: apri la pagina Facebook, premi
   <kbd>Cmd</kbd>+<kbd>Opt</kbd>+<kbd>J</kbd>, incolla tutto il contenuto di
   `tools/console/fb_scrape_console.js`, premi <kbd>Invio</kbd>, poi scrivi
   `fbScrape.run()` e premi <kbd>Invio</kbd>. Quando ha finito, scrivi
   `fbScrape.saveJSON()`: si scarica un file `fb_posts_....json` nella cartella
   *Download*.
2. **Importare** dal Terminale (nella cartella dei ricordi):

   ```
   python3 tools/import_console_dump.py ~/Downloads/fb_posts_NOME_DEL_FILE.json
   ```

   Si possono passare più file in una volta:

   ```
   python3 tools/import_console_dump.py ~/Downloads/fb_posts_ricerca_*.json ~/Downloads/fb_posts_feed_*.json
   ```

   L'importazione è una **fusione**, non un'aggiunta: i ricordi già presenti
   vengono aggiornati (un messaggio intero sostituisce l'anteprima tagliata da
   Facebook, un collegamento fresco sostituisce una foto scaduta) e solo quelli
   nuovi vengono aggiunti in fondo. Rilanciare lo stesso file non cambia niente.
   Un messaggio già completo non viene mai riscritto: se correggi a mano una
   parola in `data/posts/<file>.json` (o dalla scheda del CMS), l'importazione la
   lascia com'è.
   Le foto vengono scaricate nella cartella giusta. Se compare il messaggio che
   manca `playwright`, si può importare solo il testo con `--media none`, oppure
   installarlo una volta sola:

   ```
   python3 -m venv .venv
   ./.venv/bin/pip install -r tools/requirements.txt
   ./.venv/bin/python tools/import_console_dump.py ~/Downloads/fb_posts_NOME_DEL_FILE.json
   ```

Istruzioni più dettagliate per la raccolta: `tools/console/README.md`.

Se qualche ricordo si ferma a metà — il testo finisce con «…» — è un'anteprima
che Facebook aveva tagliato dietro il pulsante *Altro*: non è rotto, è
incompleto. Basta raccoglierlo di nuovo con l'*Altro* aperto e reimportare, e il
testo intero prende il posto dell'anteprima. Per sapere quali sono:

```
python3 tools/audit_truncated.py
```

> Le foto di Facebook sono collegate da indirizzi che scadono dopo pochi giorni:
> se raccogli i messaggi, importali lo stesso giorno.

## Controllare cosa si vede

La presentazione mostra tutto quello che non è marcato `relevant: false`: un
post raccolto da una ricerca o da una pagina arriva sullo schermo anche se
nessuno lo ha giudicato. Per sapere cosa c'è dentro:

```
python3 tools/audit_relevance.py
```

Lo script legge il file come lo legge la pagina e separa due gruppi:

- i casi che una regola chiude da sola (solo un augurio, un testo di poche
  parole senza il nome, una riga senza testo né foto, un messaggio ripetuto);
- tutto il resto, da leggere.

`--ids` stampa solo gli identificativi dei casi segnalati, pronti per
`remove_posts.py`; `--csv FILE` esporta il foglio completo; `--excerpts` stampa
i post da leggere a blocchi, con `--offset`/`--limit` per avanzare.

Le regole non cancellano niente: elencano e basta. La decisione resta da
leggere, perché la cancellazione è definitiva.

## 7. Togliere un ricordo

Se un post non c'entra (un augurio di compleanno, una pubblicità, un post che
non è un ricordo), si toglie così, copiando l'identificativo dall'indirizzo
(`...#fb_10237650532620953`):

```
python3 tools/remove_posts.py fb_10237650532620953 --reason "auguri di compleanno"
```

Si possono togliere più post in una volta, elencandoli. Il post sparisce dalla
presentazione, la sua cartella di foto viene cancellata e l'identificativo
finisce in `data/excluded.json`: così, se un giorno si reimporta lo stesso file
di Facebook, quel post **non torna**. `data/excluded.json` va tenuto insieme
agli altri dati.

Vale anche per i pensieri arrivati dal sito (gli identificativi cominciano con
`site_`): si tolgono con lo stesso comando e, reimportando lo stesso CSV, non
tornano.

> Attenzione a togliere un'anteprima tagliata (un testo che finisce con «…»): se
> il post ha un indirizzo Facebook (`fb_…`) l'identificativo resta lo stesso, e
> con quello in `data/excluded.json` il testo completo non si potrà più
> importare. Per un'anteprima la strada è l'importazione (vedi sopra), non la
> rimozione.

## 8. Modificare il sito con il CMS

I testi e i ricordi si possono modificare dal browser, senza Terminale, con
[Pages CMS](https://app.pagescms.org). Il CMS non tiene una copia dei contenuti:
legge e scrive direttamente i file di questa cartella su GitHub. Ogni salvataggio
è un commit sul ramo `main`.

### Preparazione (una volta sola)

1. Aprire **https://app.pagescms.org** e accedere con GitHub.
2. Installare l'app di Pages CMS sul repository
   `tezzutezzu/annibale-memorial` (serve un account con permesso di scrittura).
3. Scegliere il repository: il CMS trova `.pages.yml` e mostra le sezioni.
4. Nelle impostazioni del repository, in **Settings → Pages → Source**, scegliere
   **GitHub Actions**. Il file `.github/workflows/pages.yml` costruisce e pubblica
   il sito a ogni commit.
5. In **Settings → Actions → General → Workflow permissions**, consentire
   **Read and write permissions**: dopo un'eliminazione il workflow aggiorna
   `data/excluded.json` e cancella le foto. Se `main` è protetto, consentire il
   push del bot oppure usare una pull request.

Per far entrare altre persone serve dare loro accesso al repository su GitHub,
oppure usare i ruoli di Pages CMS Pro (invito via email).

### Cosa si può modificare

- **Frontespizio**: sopratitolo, titolo, pensiero, testo del pulsante e foto.
  Il pensiero ha un editor con testo formattato (per esempio il grassetto su
  «bollenti spiriti»).
- **Video**: introduzione, sezioni e schede. Per ogni video si modificano titolo,
  riga sotto il titolo, codice YouTube e anteprima; le sezioni e i video si
  possono aggiungere, togliere e riordinare.
- **Playlist**: introduzione, indirizzo Spotify e brani (titolo, artista, codice
  del brano, durata), nell'ordine in cui compaiono.
- **Crediti**: titolo e testo.
- **Ricordi**: una scheda per ogni memoria, con testo, autore, profilo Facebook,
  link al post, visibilità e foto. Si possono creare nuove memorie, eliminarle e
  cambiarne la posizione.
  - **Posizione** decide l'ordine nella presentazione. Le memorie esistenti
    usano numeri distanziati di 10 (`0`, `10`, `20`, …): per inserirne una tra
    due basta un numero intermedio (per esempio `2455`). Le nuove partono da
    `9999`, cioè in fondo.
  - Il **Titolo** serve solo all'elenco nel CMS; la presentazione non lo mostra.
  - Togliere la spunta a **Mostra nella presentazione** nasconde la memoria senza
    cancellarla.
  - Eliminare una scheda rimuove la memoria: il workflow aggiunge il suo
    identificativo a `data/excluded.json` e cancella la cartella delle foto, così
    reimportando un vecchio dump non torna.
- **Ricordi (pagina)**: resta il file HTML della presentazione, nell'editor del
  codice.
- **Ricordi esclusi**: `data/excluded.json`, l'elenco di ciò che non deve tornare.
- **Immagini del sito** (`assets/`) e **Foto dei ricordi** (`data/media/`): si
  possono caricare, sostituire e scaricare. Caricare una foto non la aggiunge da
  sola a una memoria: va scelta nella scheda del ricordo.

I testi di frontespizio, video, playlist e crediti stanno in `data/pages/*.json`.
Le memorie stanno in `data/posts/<file>.json`. `data/posts.jsonl` e
`data/posts.csv` sono generati da questi file: non si modificano a mano.

### Come viene pubblicata una modifica

1. Il CMS salva uno o più file in `data/posts/` (o `data/pages/`).
2. GitHub Actions esegue `tools/build_site.py`: rigenera `data/posts.jsonl`,
   prepara `_site/` e pubblica il sito.
3. Se è stata eliminata una memoria, il workflow registra anche l'esclusione e
   cancella le sue foto.

Non c'è un'anteprima delle pagine dentro il CMS. Dopo aver salvato, aspettare la
fine del workflow e controllare il sito vero; ogni salvataggio resta nella
cronologia di GitHub e si può annullare da lì.

### Lavorare in locale

Dopo aver preso dal CMS una modifica ai ricordi, o dopo un'importazione:

```
python3 tools/build_posts_store.py
python3 -m http.server 8899
```

`python3 tools/build_site.py` costruisce la cartella `_site/` esattamente come la
pubblica GitHub Actions.

> Anche il frontespizio, i video, la playlist e i crediti leggono i testi da
> `data/pages/`: aperti con un doppio clic sull'HTML (senza server) restano con i
> testi di riserva, ma video e playlist non si popolano. Aprire sempre il sito
> dal server, come spiegato al punto 1.

## 9. Una nota

I messaggi e le foto sono di chi li ha scritti: questa presentazione serve per
ricordare Annibale tra noi, non per essere pubblicata altrove. Anche i pensieri
lasciati dal sito vengono pubblicati solo con il consenso di chi li scrive, e
chiunque può chiederne la rimozione.
