#!/usr/bin/env python3
"""Generate privacy/<lang>.html and terms/<lang>.html for every language.

Privacy texts are below; terms texts are in terms_texts.py.
Run from the repository root:  python3 tools/build_site.py
The English pages are the reference; translations must say the same thing.
Keep the file names: the English URLs are declared in Google Play.
"""
from html import escape
from pathlib import Path

from terms_texts import TERMS

UPDATED = "2026-12-17"
APP = "WordSail: Speed Reader (RSVP)"
GOOGLE = "https://policies.google.com/privacy"

# Order of the language bar. Each entry: code, html lang, native name, texts.
# Texts: list of (heading, paragraph). "{google}" marks the Google policy link,
# whose label is the "glink" value.
LANGS = [
 ("en", "en", "English", dict(
  title="Privacy Policy", home="All documents", glink="privacy policy",
  secs=[
   ("Summary", "WordSail does not collect, store on our servers, sell or share any personal data. There is no account, no ads, no analytics and no tracking. Everything you read in WordSail stays on your device."),
   ("Who we are", f"The app \"{APP}\" (package app.wordsail) is published by Federico Comitini. Contact: the developer email address shown on WordSail's Google Play page."),
   ("Data on your device", "The documents and text you open, your library, reading positions, settings, themes, reading statistics and your Pro status are saved only in the app's private storage on your phone. We cannot see them. They are deleted when you uninstall the app or clear its data."),
   ("Files and text you open", "When you open a file with WordSail (through Android's \"Open with\", the file picker or Share), or send selected text to it with the \"Speed read\" option in another app's text menu, the app reads that file or text only to show it to you and to speed-read it. It asks for no permission to browse your storage; Android gives it access only to what you choose to send."),
   ("Web articles", "WordSail uses the internet only when you ask it to add a web article. It then downloads that page directly from the website you chose, as a browser would. We do not receive the link or the page. The website may log the request as it would for any visitor."),
   ("No accounts, ads or analytics", "WordSail has no user account, no advertising, no advertising ID use, no analytics and no crash-reporting service. It does not ask for your location, contacts or any sensitive permission."),
   ("Purchases", "WordSail Pro is a one-time in-app purchase handled entirely by Google Play. Google processes your payment data under its own {google}. We only receive from Google Play a confirmation that the purchase is valid; we do not receive your name, card or payment details."),
   ("Third parties and transfers", "Apart from Google Play (app distribution and purchases) and the websites you choose to import articles from, no third party is contacted by the app. The app does not transmit personal data off your device."),
   ("Children", "WordSail is suitable for all ages and collects no data from anyone, including children."),
   ("Your rights", "Because we hold no personal data about you, there is nothing to access or erase on our side. If you nevertheless believe we hold data about you, or wish to exercise your rights under the GDPR (access, rectification, erasure, objection) or lodge a complaint with your supervisory authority (e.g. CNIL in France, Garante in Italy), write to the developer email address shown on WordSail's Google Play page."),
   ("Changes", f"If the app ever changes how it handles data, this policy will be updated before the change and the date below revised. Last updated: {UPDATED}."),
  ])),
 ("it", "it", "Italiano", dict(
  title="Informativa sulla privacy", home="Tutti i documenti", glink="informativa sulla privacy",
  secs=[
   ("In sintesi", "WordSail non raccoglie, non conserva sui nostri server, non vende e non condivide alcun dato personale. Non ci sono account, pubblicità, statistiche d'uso né tracciamento. Tutto ciò che leggi in WordSail resta sul tuo dispositivo."),
   ("Chi siamo", f"L'app \"{APP}\" (pacchetto app.wordsail) è pubblicata da Federico Comitini. Contatto: l'indirizzo email dello sviluppatore indicato nella pagina di WordSail su Google Play."),
   ("Dati sul tuo dispositivo", "I documenti e i testi che apri, la tua libreria, le posizioni di lettura, le impostazioni, i temi, le statistiche di lettura e lo stato Pro sono salvati solo nella memoria privata dell'app sul tuo telefono. Noi non possiamo vederli. Vengono cancellati quando disinstalli l'app o ne cancelli i dati."),
   ("File e testi che apri", "Quando apri un file con WordSail (tramite \"Apri con\" di Android, il selettore di file o Condividi), oppure le invii del testo selezionato con l'opzione \"Speed read\" nel menu del testo di un'altra app, l'app legge quel file o testo solo per mostrartelo e per la lettura veloce. Non chiede alcun permesso per esplorare la memoria; Android le dà accesso solo a ciò che scegli di inviare."),
   ("Articoli web", "WordSail usa internet solo quando le chiedi di aggiungere un articolo web. In quel caso scarica la pagina direttamente dal sito che hai scelto, come farebbe un browser. Noi non riceviamo né il link né la pagina. Il sito può registrare la richiesta come per qualsiasi visitatore."),
   ("Niente account, pubblicità o statistiche", "WordSail non ha account utente, pubblicità, uso dell'ID pubblicitario, statistiche d'uso né servizi di segnalazione degli arresti anomali. Non chiede la tua posizione, i tuoi contatti né alcun permesso sensibile."),
   ("Acquisti", "WordSail Pro è un acquisto in-app una tantum gestito interamente da Google Play. Google tratta i dati di pagamento secondo la propria {google}. Da Google Play riceviamo solo la conferma che l'acquisto è valido; non riceviamo il tuo nome, la carta né i dati di pagamento."),
   ("Terze parti e trasferimenti", "A parte Google Play (distribuzione dell'app e acquisti) e i siti da cui scegli di importare articoli, l'app non contatta alcuna terza parte. L'app non trasmette dati personali al di fuori del tuo dispositivo."),
   ("Minori", "WordSail è adatta a tutte le età e non raccoglie dati da nessuno, minori compresi."),
   ("I tuoi diritti", "Poiché non deteniamo dati personali su di te, non c'è nulla da consultare o cancellare da parte nostra. Se ritieni comunque che deteniamo dati che ti riguardano, o desideri esercitare i tuoi diritti ai sensi del GDPR (accesso, rettifica, cancellazione, opposizione) o presentare un reclamo all'autorità di controllo (ad es. il Garante in Italia, la CNIL in Francia), scrivi all'indirizzo email dello sviluppatore indicato nella pagina di WordSail su Google Play."),
   ("Modifiche", f"Se l'app cambierà il modo in cui tratta i dati, questa informativa sarà aggiornata prima della modifica e la data qui sotto sarà rivista. Ultimo aggiornamento: {UPDATED}."),
  ])),
 ("es", "es", "Español", dict(
  title="Política de privacidad", home="Todos los documentos", glink="política de privacidad",
  secs=[
   ("Resumen", "WordSail no recopila, no almacena en nuestros servidores, no vende ni comparte ningún dato personal. No hay cuenta, ni anuncios, ni analíticas, ni seguimiento. Todo lo que lees en WordSail se queda en tu dispositivo."),
   ("Quiénes somos", f"La app \"{APP}\" (paquete app.wordsail) está publicada por Federico Comitini. Contacto: la dirección de correo del desarrollador que figura en la página de WordSail en Google Play."),
   ("Datos en tu dispositivo", "Los documentos y textos que abres, tu biblioteca, tus posiciones de lectura, ajustes, temas, estadísticas de lectura y tu estado Pro se guardan solo en el almacenamiento privado de la app en tu teléfono. Nosotros no podemos verlos. Se eliminan al desinstalar la app o borrar sus datos."),
   ("Archivos y textos que abres", "Cuando abres un archivo con WordSail (mediante \"Abrir con\" de Android, el selector de archivos o Compartir), o le envías texto seleccionado con la opción \"Speed read\" del menú de texto de otra app, la app lee ese archivo o texto solo para mostrártelo y leerlo a alta velocidad. No pide ningún permiso para explorar tu almacenamiento; Android solo le da acceso a lo que tú decides enviar."),
   ("Artículos web", "WordSail usa internet solo cuando le pides añadir un artículo web. Entonces descarga esa página directamente del sitio que elegiste, como lo haría un navegador. Nosotros no recibimos el enlace ni la página. El sitio web puede registrar la solicitud como con cualquier visitante."),
   ("Sin cuentas, anuncios ni analíticas", "WordSail no tiene cuenta de usuario, ni publicidad, ni uso del ID de publicidad, ni analíticas, ni servicio de informes de fallos. No pide tu ubicación, tus contactos ni ningún permiso sensible."),
   ("Compras", "WordSail Pro es una compra única dentro de la app gestionada íntegramente por Google Play. Google trata tus datos de pago según su propia {google}. De Google Play solo recibimos la confirmación de que la compra es válida; no recibimos tu nombre, tu tarjeta ni tus datos de pago."),
   ("Terceros y transferencias", "Aparte de Google Play (distribución de la app y compras) y de los sitios web de los que decides importar artículos, la app no contacta con ningún tercero. La app no transmite datos personales fuera de tu dispositivo."),
   ("Menores", "WordSail es apta para todas las edades y no recopila datos de nadie, menores incluidos."),
   ("Tus derechos", "Como no tenemos datos personales tuyos, no hay nada que consultar o borrar por nuestra parte. Si aun así crees que tenemos datos sobre ti, o deseas ejercer tus derechos según el RGPD (acceso, rectificación, supresión, oposición) o presentar una reclamación ante tu autoridad de control (p. ej. la AEPD en España), escribe a la dirección de correo del desarrollador que figura en la página de WordSail en Google Play."),
   ("Cambios", f"Si la app cambia alguna vez su forma de tratar los datos, esta política se actualizará antes del cambio y se revisará la fecha de abajo. Última actualización: {UPDATED}."),
  ])),
 ("fr", "fr", "Français", dict(
  title="Politique de confidentialité", home="Tous les documents", glink="politique de confidentialité",
  secs=[
   ("En bref", "WordSail ne collecte, ne stocke sur nos serveurs, ne vend ni ne partage aucune donnée personnelle. Pas de compte, pas de publicité, pas de statistiques d'usage, pas de pistage. Tout ce que vous lisez dans WordSail reste sur votre appareil."),
   ("Qui sommes-nous", f"L'application « {APP} » (paquet app.wordsail) est publiée par Federico Comitini. Contact : l'adresse e-mail du développeur indiquée sur la page de WordSail dans Google Play."),
   ("Données sur votre appareil", "Les documents et textes que vous ouvrez, votre bibliothèque, vos positions de lecture, réglages, thèmes, statistiques de lecture et votre statut Pro sont enregistrés uniquement dans le stockage privé de l'application sur votre téléphone. Nous ne pouvons pas les voir. Ils sont supprimés lorsque vous désinstallez l'application ou effacez ses données."),
   ("Fichiers et textes que vous ouvrez", "Lorsque vous ouvrez un fichier avec WordSail (via « Ouvrir avec » d'Android, le sélecteur de fichiers ou Partager), ou lui envoyez un texte sélectionné avec l'option « Speed read » du menu de texte d'une autre application, l'application lit ce fichier ou ce texte uniquement pour vous l'afficher et le lire en lecture rapide. Elle ne demande aucune autorisation pour parcourir votre stockage ; Android ne lui donne accès qu'à ce que vous choisissez d'envoyer."),
   ("Articles web", "WordSail n'utilise internet que lorsque vous lui demandez d'ajouter un article web. Elle télécharge alors cette page directement depuis le site que vous avez choisi, comme le ferait un navigateur. Nous ne recevons ni le lien ni la page. Le site peut enregistrer la requête comme pour tout visiteur."),
   ("Ni compte, ni publicité, ni statistiques", "WordSail n'a ni compte utilisateur, ni publicité, ni utilisation de l'identifiant publicitaire, ni statistiques d'usage, ni service de rapport de plantage. Elle ne demande ni votre position, ni vos contacts, ni aucune autorisation sensible."),
   ("Achats", "WordSail Pro est un achat intégré unique géré entièrement par Google Play. Google traite vos données de paiement selon sa propre {google}. Nous recevons seulement de Google Play la confirmation que l'achat est valide ; nous ne recevons ni votre nom, ni votre carte, ni vos données de paiement."),
   ("Tiers et transferts", "En dehors de Google Play (distribution de l'application et achats) et des sites web dont vous choisissez d'importer des articles, l'application ne contacte aucun tiers. L'application ne transmet aucune donnée personnelle hors de votre appareil."),
   ("Enfants", "WordSail convient à tous les âges et ne collecte de données auprès de personne, enfants compris."),
   ("Vos droits", "Comme nous ne détenons aucune donnée personnelle vous concernant, il n'y a rien à consulter ou à effacer de notre côté. Si vous pensez néanmoins que nous détenons des données vous concernant, ou souhaitez exercer vos droits au titre du RGPD (accès, rectification, effacement, opposition) ou introduire une réclamation auprès de votre autorité de contrôle (par ex. la CNIL en France), écrivez à l'adresse e-mail du développeur indiquée sur la page de WordSail dans Google Play."),
   ("Modifications", f"Si l'application change un jour sa façon de traiter les données, cette politique sera mise à jour avant le changement et la date ci-dessous révisée. Dernière mise à jour : {UPDATED}."),
  ])),
 ("de", "de", "Deutsch", dict(
  title="Datenschutzerklärung", home="Alle Dokumente", glink="Datenschutzerklärung",
  secs=[
   ("Zusammenfassung", "WordSail erhebt keine personenbezogenen Daten, speichert sie nicht auf unseren Servern, verkauft sie nicht und gibt sie nicht weiter. Es gibt kein Konto, keine Werbung, keine Analyse und kein Tracking. Alles, was du in WordSail liest, bleibt auf deinem Gerät."),
   ("Wer wir sind", f"Die App „{APP}“ (Paket app.wordsail) wird von Federico Comitini veröffentlicht. Kontakt: die E-Mail-Adresse des Entwicklers auf der Google-Play-Seite von WordSail."),
   ("Daten auf deinem Gerät", "Die Dokumente und Texte, die du öffnest, deine Bibliothek, Lesepositionen, Einstellungen, Designs, Lesestatistiken und dein Pro-Status werden nur im privaten Speicher der App auf deinem Telefon gespeichert. Wir können sie nicht sehen. Sie werden gelöscht, wenn du die App deinstallierst oder ihre Daten löschst."),
   ("Dateien und Texte, die du öffnest", "Wenn du eine Datei mit WordSail öffnest (über „Öffnen mit“ von Android, die Dateiauswahl oder Teilen) oder markierten Text über die Option „Speed read“ im Textmenü einer anderen App an sie sendest, liest die App diese Datei oder diesen Text nur, um ihn dir anzuzeigen und schnell vorzulesen. Sie fordert keine Berechtigung zum Durchsuchen deines Speichers an; Android gibt ihr nur Zugriff auf das, was du ihr sendest."),
   ("Webartikel", "WordSail nutzt das Internet nur, wenn du einen Webartikel hinzufügen möchtest. Die App lädt diese Seite dann direkt von der gewählten Website herunter, wie ein Browser. Wir erhalten weder den Link noch die Seite. Die Website kann die Anfrage wie bei jedem Besucher protokollieren."),
   ("Kein Konto, keine Werbung, keine Analyse", "WordSail hat kein Benutzerkonto, keine Werbung, keine Nutzung der Werbe-ID, keine Analyse und keinen Absturzbericht-Dienst. Die App fragt weder nach deinem Standort noch nach deinen Kontakten oder sensiblen Berechtigungen."),
   ("Käufe", "WordSail Pro ist ein einmaliger In-App-Kauf, der vollständig über Google Play abgewickelt wird. Google verarbeitet deine Zahlungsdaten gemäß seiner eigenen {google}. Wir erhalten von Google Play nur die Bestätigung, dass der Kauf gültig ist; deinen Namen, deine Karte oder Zahlungsdaten erhalten wir nicht."),
   ("Dritte und Übermittlungen", "Abgesehen von Google Play (Vertrieb der App und Käufe) und den Websites, von denen du Artikel importierst, kontaktiert die App keine Dritten. Die App überträgt keine personenbezogenen Daten von deinem Gerät."),
   ("Kinder", "WordSail ist für alle Altersgruppen geeignet und erhebt von niemandem Daten, auch nicht von Kindern."),
   ("Deine Rechte", "Da wir keine personenbezogenen Daten über dich besitzen, gibt es bei uns nichts einzusehen oder zu löschen. Falls du dennoch glaubst, dass wir Daten über dich haben, oder deine Rechte nach der DSGVO (Auskunft, Berichtigung, Löschung, Widerspruch) ausüben oder bei deiner Aufsichtsbehörde Beschwerde einlegen möchtest, schreibe an die E-Mail-Adresse des Entwicklers auf der Google-Play-Seite von WordSail."),
   ("Änderungen", f"Sollte die App den Umgang mit Daten jemals ändern, wird diese Erklärung vor der Änderung aktualisiert und das Datum unten angepasst. Zuletzt aktualisiert: {UPDATED}."),
  ])),
 ("pt-BR", "pt-BR", "Português (Brasil)", dict(
  title="Política de privacidade", home="Todos os documentos", glink="política de privacidade",
  secs=[
   ("Resumo", "O WordSail não coleta, não armazena em nossos servidores, não vende nem compartilha nenhum dado pessoal. Não há conta, anúncios, análises nem rastreamento. Tudo o que você lê no WordSail fica no seu dispositivo."),
   ("Quem somos", f"O app \"{APP}\" (pacote app.wordsail) é publicado por Federico Comitini. Contato: o endereço de e-mail do desenvolvedor exibido na página do WordSail no Google Play."),
   ("Dados no seu dispositivo", "Os documentos e textos que você abre, sua biblioteca, posições de leitura, configurações, temas, estatísticas de leitura e seu status Pro são salvos apenas no armazenamento privado do app no seu celular. Nós não podemos vê-los. Eles são apagados quando você desinstala o app ou limpa os dados dele."),
   ("Arquivos e textos que você abre", "Quando você abre um arquivo com o WordSail (pelo \"Abrir com\" do Android, pelo seletor de arquivos ou por Compartilhar) ou envia um texto selecionado com a opção \"Speed read\" do menu de texto de outro app, o app lê esse arquivo ou texto apenas para mostrá-lo a você e fazer a leitura rápida. Ele não pede permissão para navegar no seu armazenamento; o Android só dá acesso ao que você escolhe enviar."),
   ("Artigos da web", "O WordSail usa a internet apenas quando você pede para adicionar um artigo da web. Ele então baixa essa página diretamente do site que você escolheu, como um navegador faria. Nós não recebemos o link nem a página. O site pode registrar a solicitação como faria com qualquer visitante."),
   ("Sem contas, anúncios ou análises", "O WordSail não tem conta de usuário, publicidade, uso do ID de publicidade, análises nem serviço de relatório de falhas. Ele não pede sua localização, seus contatos nem qualquer permissão sensível."),
   ("Compras", "O WordSail Pro é uma compra única no app, processada inteiramente pelo Google Play. O Google trata seus dados de pagamento de acordo com a própria {google}. Do Google Play recebemos apenas a confirmação de que a compra é válida; não recebemos seu nome, cartão nem dados de pagamento."),
   ("Terceiros e transferências", "Além do Google Play (distribuição do app e compras) e dos sites dos quais você escolhe importar artigos, o app não contata nenhum terceiro. O app não transmite dados pessoais para fora do seu dispositivo."),
   ("Crianças", "O WordSail é adequado para todas as idades e não coleta dados de ninguém, inclusive crianças."),
   ("Seus direitos", "Como não temos nenhum dado pessoal seu, não há nada a acessar ou apagar do nosso lado. Se mesmo assim você acredita que temos dados seus, ou deseja exercer seus direitos previstos na LGPD ou no GDPR (acesso, correção, eliminação, oposição) ou apresentar uma reclamação à autoridade de proteção de dados (por ex. a ANPD no Brasil), escreva para o e-mail do desenvolvedor exibido na página do WordSail no Google Play."),
   ("Alterações", f"Se o app mudar a forma como trata os dados, esta política será atualizada antes da mudança e a data abaixo será revisada. Última atualização: {UPDATED}."),
  ])),
 ("ru", "ru", "Русский", dict(
  title="Политика конфиденциальности", home="Все документы", glink="политикой конфиденциальности",
  secs=[
   ("Кратко", "WordSail не собирает, не хранит на наших серверах, не продаёт и не передаёт никаких персональных данных. Нет учётной записи, рекламы, аналитики и отслеживания. Всё, что вы читаете в WordSail, остаётся на вашем устройстве."),
   ("Кто мы", f"Приложение «{APP}» (пакет app.wordsail) публикует Federico Comitini. Контакт: адрес электронной почты разработчика, указанный на странице WordSail в Google Play."),
   ("Данные на вашем устройстве", "Документы и тексты, которые вы открываете, ваша библиотека, позиции чтения, настройки, темы, статистика чтения и статус Pro хранятся только в закрытом хранилище приложения на вашем телефоне. Мы их не видим. Они удаляются при удалении приложения или очистке его данных."),
   ("Файлы и тексты, которые вы открываете", "Когда вы открываете файл в WordSail (через «Открыть с помощью» Android, выбор файла или «Поделиться») или отправляете выделенный текст через пункт «Speed read» в текстовом меню другого приложения, приложение читает этот файл или текст только для того, чтобы показать его вам и воспроизвести в режиме быстрого чтения. Оно не запрашивает разрешения на просмотр хранилища; Android даёт ему доступ только к тому, что вы решили отправить."),
   ("Веб-статьи", "WordSail использует интернет только тогда, когда вы просите добавить веб-статью. Тогда приложение загружает эту страницу напрямую с выбранного вами сайта, как это сделал бы браузер. Мы не получаем ни ссылку, ни страницу. Сайт может записать запрос, как для любого посетителя."),
   ("Без учётных записей, рекламы и аналитики", "В WordSail нет учётной записи пользователя, рекламы, использования рекламного идентификатора, аналитики и службы отчётов о сбоях. Приложение не запрашивает ваше местоположение, контакты или иные чувствительные разрешения."),
   ("Покупки", "WordSail Pro — разовая покупка в приложении, полностью обрабатываемая Google Play. Google обрабатывает ваши платёжные данные в соответствии со своей {google}. Мы получаем от Google Play только подтверждение действительности покупки; мы не получаем ваше имя, данные карты или платёжные данные."),
   ("Третьи лица и передача данных", "Кроме Google Play (распространение приложения и покупки) и сайтов, с которых вы решаете импортировать статьи, приложение не обращается ни к каким третьим лицам. Приложение не передаёт персональные данные за пределы вашего устройства."),
   ("Дети", "WordSail подходит для любого возраста и ни у кого не собирает данные, в том числе у детей."),
   ("Ваши права", "Поскольку у нас нет ваших персональных данных, с нашей стороны нечего предоставлять или удалять. Если вы всё же считаете, что у нас есть данные о вас, или хотите воспользоваться своими правами (доступ, исправление, удаление, возражение) либо подать жалобу в надзорный орган, напишите на адрес электронной почты разработчика, указанный на странице WordSail в Google Play."),
   ("Изменения", f"Если приложение когда-либо изменит порядок обработки данных, эта политика будет обновлена до изменения, а дата ниже — пересмотрена. Последнее обновление: {UPDATED}."),
  ])),
 ("ja", "ja", "日本語", dict(
  title="プライバシーポリシー", home="すべての文書", glink="プライバシーポリシー",
  secs=[
   ("概要", "WordSail は個人データを収集せず、当方のサーバーに保存せず、販売も共有もしません。アカウント、広告、分析、トラッキングは一切ありません。WordSail で読むものはすべてお使いの端末内にとどまります。"),
   ("運営者", f"アプリ「{APP}」（パッケージ名 app.wordsail）は Federico Comitini が公開しています。連絡先：Google Play の WordSail ページに記載されている開発者のメールアドレス。"),
   ("端末内のデータ", "開いた文書やテキスト、ライブラリ、読書位置、設定、テーマ、読書統計、Pro の購入状態は、スマートフォン上のアプリ専用ストレージにのみ保存されます。当方がこれらを見ることはできません。アプリをアンインストールするか、アプリのデータを消去すると削除されます。"),
   ("開くファイルとテキスト", "WordSail でファイルを開いたとき（Android の「アプリで開く」、ファイル選択、共有から）、または他のアプリのテキストメニューの「Speed read」で選択したテキストを送ったとき、アプリはそのファイルやテキストを表示と速読のためだけに読み込みます。ストレージを閲覧する権限は求めず、Android はあなたが送ると決めたものだけへのアクセスを許可します。"),
   ("ウェブ記事", "WordSail がインターネットを使うのは、ウェブ記事の追加を指示されたときだけです。その場合、選ばれたウェブサイトからブラウザと同じように直接ページをダウンロードします。当方がリンクやページを受け取ることはありません。ウェブサイト側は、通常の訪問者と同様にリクエストを記録する場合があります。"),
   ("アカウント・広告・分析なし", "WordSail にはユーザーアカウント、広告、広告 ID の利用、分析、クラッシュレポートサービスはありません。位置情報、連絡先、その他の機密性の高い権限も求めません。"),
   ("購入", "WordSail Pro は Google Play がすべて処理する買い切りのアプリ内購入です。支払いデータは Google が自社の{google}に従って処理します。当方が Google Play から受け取るのは購入が有効であるという確認のみで、氏名、カード情報、支払い情報は受け取りません。"),
   ("第三者とデータの移転", "Google Play（アプリの配信と購入）と、記事の取り込み元としてあなたが選んだウェブサイトを除き、アプリが第三者に接続することはありません。アプリが個人データを端末外に送信することはありません。"),
   ("子ども", "WordSail はすべての年齢に適しており、子どもを含め誰からもデータを収集しません。"),
   ("あなたの権利", "当方はあなたの個人データを保有していないため、当方側で開示や削除の対象となるものはありません。それでも当方があなたのデータを保有しているとお考えの場合、または GDPR などに基づく権利（開示、訂正、消去、異議）を行使したい場合や監督機関に苦情を申し立てたい場合は、Google Play の WordSail ページに記載されている開発者のメールアドレスまでご連絡ください。"),
   ("変更", f"アプリのデータの取り扱いが変わる場合は、変更前に本ポリシーを更新し、下記の日付を改めます。最終更新日：{UPDATED}。"),
  ])),
 ("ko", "ko", "한국어", dict(
  title="개인정보 처리방침", home="모든 문서", glink="개인정보처리방침",
  secs=[
   ("요약", "WordSail은 어떠한 개인정보도 수집하거나, 당사 서버에 저장하거나, 판매하거나, 공유하지 않습니다. 계정, 광고, 분석, 추적이 없습니다. WordSail에서 읽는 모든 내용은 기기에만 남습니다."),
   ("운영자", f"앱 \"{APP}\"(패키지 app.wordsail)은 Federico Comitini가 게시합니다. 연락처: Google Play의 WordSail 페이지에 표시된 개발자 이메일 주소."),
   ("기기에 저장되는 데이터", "여는 문서와 텍스트, 라이브러리, 읽기 위치, 설정, 테마, 읽기 통계, Pro 상태는 휴대전화의 앱 전용 저장공간에만 저장됩니다. 당사는 이를 볼 수 없습니다. 앱을 삭제하거나 앱 데이터를 지우면 함께 삭제됩니다."),
   ("여는 파일과 텍스트", "WordSail로 파일을 열거나(Android의 \"연결 프로그램\", 파일 선택기 또는 공유를 통해) 다른 앱의 텍스트 메뉴에서 \"Speed read\" 옵션으로 선택한 텍스트를 보내면, 앱은 그 파일이나 텍스트를 보여 주고 빠르게 읽어 주기 위해서만 읽습니다. 저장공간을 탐색하는 권한은 요청하지 않으며, Android는 사용자가 보내기로 선택한 것에만 접근을 허용합니다."),
   ("웹 기사", "WordSail은 웹 기사를 추가하라고 요청할 때만 인터넷을 사용합니다. 이때 선택한 웹사이트에서 브라우저처럼 해당 페이지를 직접 내려받습니다. 당사는 링크나 페이지를 받지 않습니다. 웹사이트는 다른 방문자와 마찬가지로 요청을 기록할 수 있습니다."),
   ("계정, 광고, 분석 없음", "WordSail에는 사용자 계정, 광고, 광고 ID 사용, 분석, 비정상 종료 보고 서비스가 없습니다. 위치, 연락처 또는 기타 민감한 권한을 요청하지 않습니다."),
   ("구매", "WordSail Pro는 Google Play가 전적으로 처리하는 1회성 인앱 구매입니다. Google은 자체 {google}에 따라 결제 정보를 처리합니다. 당사는 Google Play로부터 구매가 유효하다는 확인만 받으며, 이름, 카드 또는 결제 정보는 받지 않습니다."),
   ("제3자 및 국외 이전", "Google Play(앱 배포 및 구매)와 사용자가 기사를 가져오기로 선택한 웹사이트 외에는 앱이 어떤 제3자에도 연결하지 않습니다. 앱은 개인정보를 기기 밖으로 전송하지 않습니다."),
   ("아동", "WordSail은 모든 연령에 적합하며, 아동을 포함해 누구로부터도 데이터를 수집하지 않습니다."),
   ("이용자의 권리", "당사는 이용자의 개인정보를 보유하지 않으므로 당사 측에서 열람하거나 삭제할 정보가 없습니다. 그럼에도 당사가 이용자에 관한 데이터를 보유하고 있다고 생각하거나, 권리(열람, 정정, 삭제, 처리 정지)를 행사하거나 감독기관에 민원을 제기하고자 하는 경우, Google Play의 WordSail 페이지에 표시된 개발자 이메일 주소로 연락해 주십시오."),
   ("변경", f"앱의 데이터 처리 방식이 바뀌는 경우, 변경 전에 이 방침을 업데이트하고 아래 날짜를 수정합니다. 최종 업데이트: {UPDATED}."),
  ])),
 ("zh-CN", "zh-CN", "简体中文", dict(
  title="隐私政策", home="所有文档", glink="隐私权政策",
  secs=[
   ("摘要", "WordSail 不收集、不在我们的服务器上存储、不出售也不共享任何个人数据。没有账户、广告、分析或跟踪。您在 WordSail 中阅读的所有内容都保留在您的设备上。"),
   ("我们是谁", f"应用“{APP}”（包名 app.wordsail）由 Federico Comitini 发布。联系方式：WordSail 在 Google Play 页面上显示的开发者电子邮件地址。"),
   ("您设备上的数据", "您打开的文档和文本、您的书库、阅读位置、设置、主题、阅读统计以及 Pro 状态仅保存在您手机上该应用的私有存储中。我们无法看到这些内容。卸载应用或清除其数据时，这些内容会被删除。"),
   ("您打开的文件和文本", "当您用 WordSail 打开文件（通过 Android 的“打开方式”、文件选择器或分享），或通过其他应用文本菜单中的“Speed read”选项发送所选文本时，应用读取该文件或文本仅用于向您显示并进行快速阅读。它不请求浏览存储空间的权限；Android 只允许它访问您选择发送的内容。"),
   ("网页文章", "只有当您要求添加网页文章时，WordSail 才会使用互联网。此时它会像浏览器一样，直接从您选择的网站下载该页面。我们不会收到该链接或页面。该网站可能会像对待任何访问者一样记录此请求。"),
   ("无账户、无广告、无分析", "WordSail 没有用户账户、广告、广告 ID 使用、分析或崩溃报告服务。它不会请求您的位置、通讯录或任何敏感权限。"),
   ("购买", "WordSail Pro 是一次性应用内购买，完全由 Google Play 处理。Google 依据其{google}处理您的支付数据。我们仅从 Google Play 收到购买有效的确认；我们不会收到您的姓名、银行卡或支付信息。"),
   ("第三方与数据传输", "除 Google Play（应用分发和购买）以及您选择从中导入文章的网站外，应用不会联系任何第三方。应用不会将个人数据传出您的设备。"),
   ("儿童", "WordSail 适合所有年龄段，不会收集任何人的数据，包括儿童。"),
   ("您的权利", "由于我们不持有您的任何个人数据，我们这里没有可供查阅或删除的内容。如果您仍然认为我们持有您的数据，或希望行使您的权利（查阅、更正、删除、反对）或向监管机构投诉，请发送邮件至 WordSail 在 Google Play 页面上显示的开发者电子邮件地址。"),
   ("变更", f"如果应用今后改变处理数据的方式，本政策将在变更前更新，并修订下方日期。最后更新：{UPDATED}。"),
  ])),
 ("pl", "pl", "Polski", dict(
  title="Polityka prywatności", home="Wszystkie dokumenty", glink="polityką prywatności",
  secs=[
   ("Podsumowanie", "WordSail nie zbiera, nie przechowuje na naszych serwerach, nie sprzedaje ani nie udostępnia żadnych danych osobowych. Nie ma konta, reklam, analityki ani śledzenia. Wszystko, co czytasz w WordSail, pozostaje na Twoim urządzeniu."),
   ("Kim jesteśmy", f"Aplikację „{APP}” (pakiet app.wordsail) publikuje Federico Comitini. Kontakt: adres e-mail dewelopera podany na stronie WordSail w Google Play."),
   ("Dane na Twoim urządzeniu", "Otwierane dokumenty i teksty, Twoja biblioteka, pozycje czytania, ustawienia, motywy, statystyki czytania i status Pro są zapisywane wyłącznie w prywatnej pamięci aplikacji na Twoim telefonie. Nie mamy do nich wglądu. Zostają usunięte po odinstalowaniu aplikacji lub wyczyszczeniu jej danych."),
   ("Pliki i teksty, które otwierasz", "Gdy otwierasz plik w WordSail (przez „Otwórz za pomocą” w Androidzie, selektor plików lub Udostępnij) albo wysyłasz zaznaczony tekst opcją „Speed read” z menu tekstu innej aplikacji, aplikacja odczytuje ten plik lub tekst wyłącznie po to, by go wyświetlić i umożliwić szybkie czytanie. Nie prosi o uprawnienie do przeglądania pamięci; Android daje jej dostęp tylko do tego, co sam zdecydujesz się wysłać."),
   ("Artykuły internetowe", "WordSail korzysta z internetu tylko wtedy, gdy poprosisz o dodanie artykułu internetowego. Pobiera wtedy tę stronę bezpośrednio z wybranej witryny, tak jak przeglądarka. Nie otrzymujemy linku ani strony. Witryna może zarejestrować żądanie jak w przypadku każdego odwiedzającego."),
   ("Bez kont, reklam i analityki", "WordSail nie ma konta użytkownika, reklam, wykorzystania identyfikatora reklamowego, analityki ani usługi raportowania awarii. Nie prosi o Twoją lokalizację, kontakty ani żadne wrażliwe uprawnienia."),
   ("Zakupy", "WordSail Pro to jednorazowy zakup w aplikacji obsługiwany w całości przez Google Play. Google przetwarza Twoje dane płatnicze zgodnie ze swoją {google}. Od Google Play otrzymujemy jedynie potwierdzenie, że zakup jest ważny; nie otrzymujemy Twojego imienia i nazwiska, karty ani danych płatniczych."),
   ("Podmioty trzecie i przekazywanie danych", "Poza Google Play (dystrybucja aplikacji i zakupy) oraz witrynami, z których zdecydujesz się importować artykuły, aplikacja nie łączy się z żadnymi podmiotami trzecimi. Aplikacja nie przesyła danych osobowych poza Twoje urządzenie."),
   ("Dzieci", "WordSail jest odpowiedni dla osób w każdym wieku i nie zbiera danych od nikogo, w tym od dzieci."),
   ("Twoje prawa", "Ponieważ nie przechowujemy żadnych Twoich danych osobowych, po naszej stronie nie ma nic do udostępnienia ani usunięcia. Jeśli mimo to uważasz, że mamy Twoje dane, lub chcesz skorzystać ze swoich praw wynikających z RODO (dostęp, sprostowanie, usunięcie, sprzeciw) albo złożyć skargę do organu nadzorczego (np. UODO w Polsce), napisz na adres e-mail dewelopera podany na stronie WordSail w Google Play."),
   ("Zmiany", f"Jeśli aplikacja kiedykolwiek zmieni sposób przetwarzania danych, niniejsza polityka zostanie zaktualizowana przed zmianą, a poniższa data poprawiona. Ostatnia aktualizacja: {UPDATED}."),
  ])),
 ("hi", "hi", "हिन्दी", dict(
  title="गोपनीयता नीति", home="सभी दस्तावेज़", glink="गोपनीयता नीति",
  secs=[
   ("सारांश", "WordSail कोई भी व्यक्तिगत डेटा एकत्र नहीं करता, हमारे सर्वर पर संग्रहीत नहीं करता, न बेचता है और न साझा करता है। कोई खाता, विज्ञापन, एनालिटिक्स या ट्रैकिंग नहीं है। आप WordSail में जो कुछ भी पढ़ते हैं, वह आपके डिवाइस पर ही रहता है।"),
   ("हम कौन हैं", f"ऐप \"{APP}\" (पैकेज app.wordsail) Federico Comitini द्वारा प्रकाशित है। संपर्क: Google Play पर WordSail के पेज पर दिखाया गया डेवलपर का ईमेल पता।"),
   ("आपके डिवाइस पर डेटा", "आपके द्वारा खोले गए दस्तावेज़ और टेक्स्ट, आपकी लाइब्रेरी, पढ़ने की स्थिति, सेटिंग्स, थीम, पढ़ने के आँकड़े और आपकी Pro स्थिति केवल आपके फ़ोन पर ऐप के निजी स्टोरेज में सहेजे जाते हैं। हम उन्हें नहीं देख सकते। ऐप अनइंस्टॉल करने या उसका डेटा साफ़ करने पर वे हट जाते हैं।"),
   ("आपके द्वारा खोली गई फ़ाइलें और टेक्स्ट", "जब आप WordSail से कोई फ़ाइल खोलते हैं (Android के \"इसके साथ खोलें\", फ़ाइल पिकर या शेयर के ज़रिए), या किसी अन्य ऐप के टेक्स्ट मेनू में \"Speed read\" विकल्प से चुना हुआ टेक्स्ट भेजते हैं, तो ऐप उस फ़ाइल या टेक्स्ट को केवल आपको दिखाने और तेज़ी से पढ़ाने के लिए पढ़ता है। यह आपके स्टोरेज को ब्राउज़ करने की कोई अनुमति नहीं माँगता; Android इसे केवल उसी तक पहुँच देता है जिसे आप भेजना चुनते हैं।"),
   ("वेब लेख", "WordSail इंटरनेट का उपयोग केवल तब करता है जब आप उससे कोई वेब लेख जोड़ने को कहते हैं। तब वह उस पेज को सीधे आपकी चुनी हुई वेबसाइट से डाउनलोड करता है, जैसे कोई ब्राउज़र करता है। हमें न लिंक मिलता है न पेज। वेबसाइट किसी भी विज़िटर की तरह इस अनुरोध को लॉग कर सकती है।"),
   ("कोई खाता, विज्ञापन या एनालिटिक्स नहीं", "WordSail में कोई उपयोगकर्ता खाता, विज्ञापन, विज्ञापन आईडी का उपयोग, एनालिटिक्स या क्रैश-रिपोर्टिंग सेवा नहीं है। यह आपका स्थान, संपर्क या कोई संवेदनशील अनुमति नहीं माँगता।"),
   ("खरीदारी", "WordSail Pro एक बार की इन-ऐप खरीदारी है जिसे पूरी तरह Google Play संभालता है। Google आपके भुगतान डेटा को अपनी {google} के अनुसार संसाधित करता है। हमें Google Play से केवल यह पुष्टि मिलती है कि खरीदारी मान्य है; हमें आपका नाम, कार्ड या भुगतान विवरण नहीं मिलता।"),
   ("तृतीय पक्ष और डेटा स्थानांतरण", "Google Play (ऐप वितरण और खरीदारी) और उन वेबसाइटों के अलावा जिनसे आप लेख आयात करना चुनते हैं, ऐप किसी तृतीय पक्ष से संपर्क नहीं करता। ऐप आपके डिवाइस से बाहर कोई व्यक्तिगत डेटा नहीं भेजता।"),
   ("बच्चे", "WordSail सभी आयु के लोगों के लिए उपयुक्त है और बच्चों सहित किसी से भी डेटा एकत्र नहीं करता।"),
   ("आपके अधिकार", "क्योंकि हमारे पास आपका कोई व्यक्तिगत डेटा नहीं है, हमारी ओर से देखने या मिटाने के लिए कुछ नहीं है। यदि फिर भी आपको लगता है कि हमारे पास आपका डेटा है, या आप अपने अधिकारों (पहुँच, सुधार, मिटाना, आपत्ति) का प्रयोग करना या किसी पर्यवेक्षी प्राधिकरण से शिकायत करना चाहते हैं, तो Google Play पर WordSail के पेज पर दिखाए गए डेवलपर के ईमेल पते पर लिखें।"),
   ("बदलाव", f"यदि ऐप कभी डेटा संभालने का तरीका बदलता है, तो बदलाव से पहले यह नीति अपडेट की जाएगी और नीचे दी गई तारीख संशोधित की जाएगी। अंतिम अपडेट: {UPDATED}।"),
  ])),
 ("ar", "ar", "العربية", dict(
  title="سياسة الخصوصية", home="جميع المستندات", glink="سياسة الخصوصية",
  secs=[
   ("ملخص", "لا يجمع WordSail أي بيانات شخصية ولا يخزّنها على خوادمنا ولا يبيعها ولا يشاركها. لا يوجد حساب ولا إعلانات ولا تحليلات ولا تتبّع. كل ما تقرؤه في WordSail يبقى على جهازك."),
   ("من نحن", f"تطبيق \"{APP}\" (الحزمة app.wordsail) ينشره Federico Comitini. للتواصل: عنوان البريد الإلكتروني للمطوّر المعروض في صفحة WordSail على Google Play."),
   ("البيانات على جهازك", "المستندات والنصوص التي تفتحها، ومكتبتك، ومواضع القراءة، والإعدادات، والسمات، وإحصاءات القراءة، وحالة Pro تُحفظ فقط في التخزين الخاص بالتطبيق على هاتفك. لا يمكننا الاطلاع عليها. وتُحذف عند إلغاء تثبيت التطبيق أو مسح بياناته."),
   ("الملفات والنصوص التي تفتحها", "عندما تفتح ملفًا باستخدام WordSail (عبر \"فتح باستخدام\" في Android أو منتقي الملفات أو المشاركة)، أو ترسل نصًا محددًا إليه عبر خيار \"Speed read\" في قائمة النص في تطبيق آخر، يقرأ التطبيق ذلك الملف أو النص فقط لعرضه عليك وقراءته بسرعة. لا يطلب أي إذن لتصفّح التخزين؛ إذ لا يمنحه Android الوصول إلا إلى ما تختار إرساله."),
   ("مقالات الويب", "لا يستخدم WordSail الإنترنت إلا عندما تطلب منه إضافة مقالة من الويب. عندها ينزّل تلك الصفحة مباشرة من الموقع الذي اخترته، كما يفعل المتصفح. لا نتلقى الرابط ولا الصفحة. وقد يسجّل الموقع الطلب كما يفعل مع أي زائر."),
   ("لا حسابات ولا إعلانات ولا تحليلات", "لا يحتوي WordSail على حساب مستخدم ولا إعلانات ولا استخدام لمعرّف الإعلانات ولا تحليلات ولا خدمة لتقارير الأعطال. ولا يطلب موقعك أو جهات اتصالك أو أي إذن حساس."),
   ("المشتريات", "WordSail Pro عملية شراء لمرة واحدة داخل التطبيق تتولاها Google Play بالكامل. تعالج Google بيانات الدفع وفق {google} الخاصة بها. لا نتلقى من Google Play سوى تأكيد بأن عملية الشراء صالحة؛ ولا نتلقى اسمك ولا بطاقتك ولا تفاصيل الدفع."),
   ("الأطراف الثالثة ونقل البيانات", "باستثناء Google Play (توزيع التطبيق والمشتريات) والمواقع التي تختار استيراد المقالات منها، لا يتصل التطبيق بأي طرف ثالث. ولا ينقل التطبيق أي بيانات شخصية خارج جهازك."),
   ("الأطفال", "WordSail مناسب لجميع الأعمار ولا يجمع بيانات من أي أحد، بما في ذلك الأطفال."),
   ("حقوقك", "بما أننا لا نحتفظ بأي بيانات شخصية عنك، فلا يوجد لدينا ما يمكن الاطلاع عليه أو حذفه. وإذا كنت تعتقد مع ذلك أننا نحتفظ ببيانات عنك، أو ترغب في ممارسة حقوقك (الوصول والتصحيح والمحو والاعتراض) أو تقديم شكوى إلى جهة رقابية، فراسل عنوان البريد الإلكتروني للمطوّر المعروض في صفحة WordSail على Google Play."),
   ("التغييرات", f"إذا غيّر التطبيق يومًا طريقة تعامله مع البيانات، فسيتم تحديث هذه السياسة قبل التغيير وتعديل التاريخ أدناه. آخر تحديث: {UPDATED}."),
  ])),
]

RTL = {"ar"}

STYLE = ("body{font:16px/1.6 system-ui,sans-serif;max-width:720px;margin:2rem auto;padding:0 1rem;color:#14182b}"
         "h1{color:#1d2bd8}h2{margin-top:1.6rem;font-size:1.15rem}a{color:#1d2bd8}nav a{margin-inline-end:1rem;display:inline-block}")


def page(lang, title, home, secs, glink=""):
    nav = " ".join(f'<a href="{c}.html" hreflang="{l}" lang="{l}">{escape(n)}</a>' for c, l, n, _ in LANGS)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{c}.html">' for c, l, _, _ in LANGS)
    link = f'<a href="{GOOGLE}">{escape(glink)}</a>'
    body = "".join(f"<h2>{escape(h)}</h2><p>{escape(p).replace('{google}', link)}</p>" for h, p in secs)
    rtl = ' dir="rtl"' if lang in RTL else ""
    return (f'<!doctype html><html lang="{lang}"{rtl}><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)} – WordSail</title>{alt}<style>{STYLE}</style></head><body>'
            f'<nav>{nav} <a href="../index.html">{escape(home)}</a></nav>'
            f'<h1>{escape(title)}</h1>{body}</body></html>\n')


def main():
    root = Path(__file__).resolve().parent.parent
    (root / "terms").mkdir(exist_ok=True)
    n_priv, n_terms = len(LANGS[0][3]["secs"]), len(TERMS["en"]["secs"])
    assert set(TERMS) == {c for c, _, _, _ in LANGS}, "terms and privacy languages differ"
    items = []
    for code, lang, name, t in LANGS:
        assert len(t["secs"]) == n_priv, code
        assert sum("{google}" in p for _, p in t["secs"]) == 1, code
        tt = TERMS[code]
        assert len(tt["secs"]) == n_terms, code
        (root / "privacy" / f"{code}.html").write_text(page(lang, t["title"], t["home"], t["secs"], t["glink"]), encoding="utf-8")
        (root / "terms" / f"{code}.html").write_text(page(lang, tt["title"], t["home"], tt["secs"]), encoding="utf-8")
        items.append(f'<li lang="{lang}">{escape(name)}: <a href="privacy/{code}.html">{escape(t["title"])}</a> · '
                     f'<a href="terms/{code}.html">{escape(tt["title"])}</a></li>')
    (root / "index.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>WordSail – documents</title><style>{STYLE}</style></head><body><h1>WordSail</h1>'
        f'<p>{APP}: an Android app for reading one word at a time at the speed you choose.</p><ul>{"".join(items)}</ul></body></html>\n',
        encoding="utf-8")


if __name__ == "__main__":
    main()
