---
description: "Схема ссылок smproxy://: добавление подписок и серверов, открытие приложения и параметры интеграции SMProxy с сайтами и панелями."
---

# Deep-links (`smproxy://`)

| Форма | Значение |
|---|---|
| `smproxy://add?url=<url-encoded https URL>` | Добавить подписку по URL |
| `smproxy://add/<https URL> · add/<base64 URL>` | То же, в виде пути |
| `smproxy://crypt1/<base64 AES-GCM зашифрованного URL>` | Добавить зашифрованную ссылку подписки (URL скрыт) |
| `smproxy://addhw/<base64 AES-GCM {"u":url,"h":hwid}>` | Подписка с привязкой к устройству — работает только на устройстве с совпадающим HWID; на других — «ссылка принадлежит другому устройству» |
| `smproxy://addhw/crypt2/<payload>` | Привязанная ссылка crypt2; нужны обновлённые клиенты, см. [совместимость](#addhw-crypt2). |
| `smproxy://import/<data>` | Автоопределение и импорт: URL подписки, ссылка на сервер (vless://, wireguard://, …), base64 любого из них или сырой .conf WireGuard/AmneziaWG (форма INCY) |
| `smproxy://onadd/<url>` | Короткая форма routing/onadd/<url> — скачать профиль маршрутизации по URL и включить (форма INCY) |
| `smproxy://connect · open` | Подключиться к выбранному серверу (форма INCY) |
| `smproxy://disconnect · close` | Отключиться |
| `smproxy://toggle` | Переключить туннель |
| `smproxy://status` | Просто открыть приложение |

Шифрование использует общий ключ AES-256-GCM; `addhw` привязывает ссылку к одному устройству (защита от «расшаривания»). Тап по ссылке проходит через обработчик deep-links; вставка в форму добавления разрешает те же формы.

**Ссылки других клиентов — вставленные или отсканированные.** Формы выше принимаются с **любой схемой**, если ссылку вставили в форму добавления или отсканировали камерой приложения: `happ://add/<url>`, `incy://import/<data>`, `v2raytun://import/<url>`, `streisand://import/<url>`, `<что угодно>://install-sub?url=…`, `sub://<base64 url>` (Shadowrocket). Зашифрованные ссылки других клиентов (`happ://crypt4/`, `incy://crypt1/`) расшифровать нельзя — приложение так и скажет. Приложение **не** перехватывает `happ://` / `incy://` в системе на Android, iOS и macOS; на Windows и Linux регистрирует их только если другого обработчика нет, так что установленный Happ или INCY свои ссылки не теряет.

Кроме собственных схем приложение зарегистрировано для `vpn://` (ссылки WireGuard/AmneziaWG, все платформы), а на Android 469+ и iOS/macOS/tvOS 2.0.17 (346)+ — для `hysteria2://`, `hy2://`, `tuic://` и `tuic5://`: такая ссылка на сервер открывается в SMProxy прямо из браузера или мессенджера.

Ссылки `anytls://` также открываются напрямую в SMProxy (Android 557+, Apple 421+, Windows/Linux 310+).

**Зашифрованные одиночные серверы (Apple 3.0.10 / сборка 395, Android 528, Windows/Linux 276).** Внутри `smproxy://crypt1/…` также может находиться поддерживаемая ссылка на одиночный сервер: WireGuard/AmneziaWG, VLESS, VMess, Trojan, Shadowsocks, SOCKS, Hysteria2, TUIC или AnyTLS (для AnyTLS нужны Android 557+, Apple 421+ или Windows/Linux 310+). Полную ссылку сервера шифруют той же оболочкой AES-GCM, что и URL подписки. Импорт выполняется локально, без попытки скачать расшифрованную ссылку как HTTP-подписку. Сервер остаётся закрытым: ссылка и конфигурация скрыты, а защищённое содержимое остаётся зашифрованным в бэкапе даже без пароля на весь бэкап. Неподдерживаемые схемы и повреждённые зашифрованные данные отклоняются.

### Локальные снимки цепочек

Android 549+, Windows/Linux 302+ и Apple 3.0.29 (415)+ распознают созданный JSON-конфиг с `meta.smproxyChain = {version: 1, hops: [...]}`. Для каждого узла сохраняются `order`, отображаемое имя сервера и необязательный ISO-код страны. Массив outbounds начинается с выхода: `proxy`, затем `smproxy-chain-N` до `smproxy-chain-0`. Вложенные outbound ссылаются через `streamSettings.sockopt.dialerProxy` на предыдущий узел в порядке подключения. DNS и правила маршрутизации первого сервера сохраняются. Его исходный proxy-target заменяется на `proxy`, то есть на всю цепочку; последнее правило TCP/UDP тоже направляет трафик в `proxy`. Служебные direct/block/DNS outbounds, на которые ссылаются правила входа, сохраняются. `meta.smproxyChain.stripIntermediate` хранит галку, а `sources` — `geoipURL`, `geositeURL` и `routingProfile` для импорта и сопряжения TV. Параметры шифрования, REALITY, TLS и транспортов копируются без изменений; существующие зависимые конфиги не разворачиваются с потерей настроек.

Такой профиль — локальный снимок, а не обновляемая ссылка подписки. Его можно импортировать как JSON и передавать через сопряжение TV. Закрытые снимки передаются в существующей оболочке `smproxy://crypt1/…`; импорт распознаёт именно структуру цепочки и сохраняет запрет просмотра. Поведение остальных зашифрованных ссылок не меняется. При отказе узла прямой outbound вместо него не подставляется.



Начиная с Android 550, Windows/Linux 303 и Apple 3.0.30 (416), маркер цепочки допускает outbounds `wireguard`, в том числе с параметрами AmneziaWG. Пакеты к Endpoint промежуточного WG проходят через `streamSettings.sockopt.dialerProxy`; для отдельного стека каждый WG-узел получает `settings.noKernelTun: true`. Ключи, peers и обфускация сохраняются. Балансировщик упрощается только при выборе единственного того же proxy и отсутствии другого fallback; правила входа перенаправляются, а не удаляются. Выбор из нескольких серверов не уплощается.


### Локальные определения автовыбора

Начиная с Android 551, Windows/Linux 304 и Apple 3.0.31 (417), пользовательские профили «Авто» используют зарезервированный маркер `meta.smproxyAuto` версии 2: `scope` (`subscription`, `all`, `favorites`), `subscriptionId` и `interval` в секундах. Это управляемая клиентом ссылка на подписки этого устройства, а не HTTP-заголовок провайдера и не балансировщик Xray. Неразрешённое определение блокируется: перед запуском туннеля клиент выбирает отвечающий сервер и применяет его полный конфиг. DNS, правила, профиль маршрутизации и геобазы сохраняют владельца — исходную подписку кандидата. Отдельное определение не содержит и не создаёт заново исходные подписки; их следует переносить через резервную копию или сопряжение приложения.


<a id="windows-companion-import"></a>

### Автоматический импорт из соседнего файла (Windows)

Начиная с Windows 305, положите `subscriptions.txt`, `subscriptions.json` или `subscriptions.conf` рядом с установщиком SMProxy либо установленным `SMProxy.exe`. Установщик копирует файлы к установленному приложению. Импорт выполняется при следующем запуске от имени текущего пользователя Windows; сам установщик не обращается к серверам подписок. Если приложение после установки не запущено, импорт ждёт первого запуска.

В `subscriptions.txt` можно записать ссылки на подписки по одной на строку (HTTP, HTTPS или ссылки SMProxy), ссылку/список в Base64 с префиксом `base64:` или без него либо список серверов. Список серверов сохраняется одной группой. Для JSON и конфигураций WireGuard/AmneziaWG используется обычный импорт приложения. Кодировка UTF-8, BOM допустим. Максимум — 4 МиБ на файл. Читаются только эти три имени; остальные файлы рядом с программой игнорируются.

Успешные записи отмечаются отдельно для каждого пользователя Windows и не импортируются повторно после перезапуска, даже если пользователь затем удалил подписку. Новые записи изменённого файла добавляются; неудачные повторяются при следующем запуске. Уже существующая подписка с тем же сохранённым источником пропускается. Показываются обычные сообщения об успехе или ошибке. Исходные файлы не удаляются. Не распространяйте файл с личными ссылками и ключами среди посторонних.


### Подбор сервера и создание профилей

В Android 553, Windows/Linux 306 и Apple 3.0.32 (418) кнопка «+» предназначена для импорта. Автовыбор и цепочки создаются на вкладке «Серверы» через ⋮ → «Создать профиль». При отсутствии подписок пункт скрыт. Клик вне меню закрывает его. На Apple TV можно создать автопрофиль и использовать готовые цепочки.

При первоначальном подборе показывается число проверенных серверов, а кнопка «Отменить» прерывает подключение. Проверки идут последовательно: подбор заканчивается после трёх успешных ответов либо окна в 25 секунд. Выбирается наименьшая задержка среди завершённых проверок; это не обещание проверить весь источник при каждом подключении. Уже выполняющийся сетевой вызов может завершиться позднее, но отменённая попытка не запускает туннель. При следующих проверках обход источника продолжается с другого места. DNS, маршрутизация и источники геобаз выбранного сервера сохраняются.


### Состояние подключения после выбора сервера

С Android 554 и Apple 3.0.33 (419) выбор сервера открывает главный экран с состоянием подключения. На Android список прокручивается к кнопке подключения; на Apple TV фокус переходит к ней. В Windows/Linux 307 состояние и выбранный сервер дополнительно видны над списком. Выбор не меняет избранное и не запускает отключённый VPN автоматически. При активном соединении сохраняется прежняя логика переключения сервера.


## AnyTLS и Xray 26.11.9

AnyTLS работает на нашем ядре Xray 26.11.9. Доступность: Android 3.0.1 (557+) — Internal testing, APK 558+, Apple 3.0.35 (421+) — TestFlight, Windows/Linux 2.0.2 (310+). Старые сборки не получают протокол автоматически; опубликованные версии App Store и Google Play production могут пока содержать прежнее ядро.

`anytls://PASSWORD@vpn.example.com:443/?sni=vpn.example.com&insecure=0#AnyTLS`

Порт по умолчанию — 443. Специальные символы пароля и имени кодируются percent-encoding. `sni` задаёт имя TLS-сервера; для IP-адреса SNI не отправляется. Проверка сертификата включена по умолчанию. Только явный `insecure=1` отключает её для этого AnyTLS-сервера. Fingerprint, ALPN, ECH и закрепление сертификата задаются обычными полями `streamSettings.tlsSettings`.

AnyTLS — обычный outbound с `protocol: "anytls"`. В `settings` находятся `address`, `port`, `password`, `idleSessionCheckInterval` (по умолчанию `30s`), `idleSessionTimeout` (по умолчанию `30s`), `minIdleSession` (по умолчанию 0), необязательный `clientMetadata` (по умолчанию пустой). Интервалы принимаются строками Go duration либо числом секунд, от нуля до 24 часов. `minIdleSession` — от 0 до 1024. Нулевой интервал выбирает значение по умолчанию. JSON также принимает имена в snake_case. Минимальное число сессий сохраняет уже открытые простаивающие соединения, а не создаёт новые заранее.

В URI эти четыре дополнительных параметра принимаются в camelCase, snake_case и kebab-case: например, `idle_session_timeout=45s&min_idle_session=2`. Это расширения совместимости SMProxy, другие клиенты не обязаны их понимать.

Полный JSON сервера помещается рядом с объектами AmneziaWG, VLESS, Trojan и других серверов в массив подписки. DNS, маршрутизация и все outbounds полной конфигурации сохраняются: несколько outbounds внутри одного объекта остаются одной конфигурацией с её балансировщиком или цепочкой. Используется JSON Xray/SMProxy; произвольная конфигурация маршрутизации sing-box автоматически не преобразуется.

Поддерживаются обычные ссылки, ответы подписок, Base64 с `base64:` и без префикса, текстовые списки, шифрованные оболочки SMProxy `crypt1`, QR и файлы конфигураций. Закрытые ссылки остаются закрытыми. AnyTLS передаёт TCP и UDP-over-TCP v2, переиспользует сессии и применяет присланные сервером схемы padding. Сначала выбираются самые новые простаивающие сессии.


Пример обычного JSON-конфига AnyTLS (его можно включать в один массив с VLESS, AmneziaWG и другими поддерживаемыми конфигами):

```json
{
  "remarks": "AnyTLS",
  "outbounds": [{
    "tag": "proxy",
    "protocol": "anytls",
    "settings": {
      "address": "vpn.example.com",
      "port": 443,
      "password": "PASSWORD",
      "idleSessionCheckInterval": "30s",
      "idleSessionTimeout": "30s",
      "minIdleSession": 0,
      "clientMetadata": ""
    },
    "streamSettings": {
      "network": "tcp",
      "security": "tls",
      "tlsSettings": {"serverName": "vpn.example.com", "fingerprint": "chrome"}
    }
  }]
}
```

### Загрузка геобаз и отмена

Android 558+, Apple 3.0.35 (421+) и Windows/Linux 310+ позволяют отменять подготовку геобаз. Обычный сетевой путь, включая работающий VPN, и резервные подключения через физические интерфейсы проверяются с ограничением времени. GeoIP и GeoSite загружаются параллельно. На Apple загрузка выполняется перед запуском нового туннеля. Отмена немедленно возвращает управление и не позволяет старой попытке позднее включить VPN.

При сетевом сбое сохраняется пригодная база именно этого источника. Встроенная база используется, если содержит нужные категории; отсутствие обязательных geo-правил показывается как ошибка, а не меняет маршрутизацию молча. Проверка сертификатов геобаз не отключается.


<a id="crypt2"></a>

<a id="addhw-crypt2"></a>

## Привязанные к устройству ссылки addhw/crypt2

**Поддерживается в Android / Android TV 597+, Apple 461+, Windows / Linux 374+. Android и десктопные сборки опубликованы; Apple 461 загружен в App Store Connect; доступность в TestFlight и выпуск в магазин зависят от ревью Apple.** Для старых клиентов используйте прежний addhw с crypt1. У обычных ссылок crypt2 — отдельные, более ранние минимальные версии ниже.

- Старый вариант и формат по умолчанию: `smproxy://addhw/<crypt1-payload>` — без изменений.
- Новый: `smproxy://addhw/crypt2/<crypt2-payload>`.
- Обновлённые клиенты также принимают явный `smproxy://addhw/crypt1/<crypt1-payload>`; для старых клиентов нужен прежний вариант без указания типа.
- Со схемой `smartvpn://` работают те же формы. Чужие схемы не обходят проверку HWID.

Шифруется UTF-8 JSON **объект** `{"u":"https://example.com/sub/abc","h":"DEVICE_HWID"}`. `u` — HTTP(S)-ссылка подписки, `h` — HWID из раздела «О приложении» SMProxy на целевом устройстве. Для crypt2 используются ровно те публичный ключ и формат пакета, которые описаны ниже; дополнительного `smproxy://crypt2/` внутри payload быть не должно.

Клиент расшифровывает JSON, сравнивает HWID без учёта регистра и импортирует URL через существующий путь привязанных ссылок. Чужой HWID, некорректный JSON/URL или ошибка проверки тега отклоняются; запасного импорта без привязки нет. Проверка одинакова при клике, сканировании QR и вставке. Это клиентская привязка, а не серверная аутентификация.

Для локальной генерации передайте `JSON.stringify({u: url, h: hwid})` опубликованному шифратору crypt2, затем замените только начальный `smproxy://crypt2/` на `smproxy://addhw/crypt2/`. Шифровать один URL недостаточно: для привязки нужны оба поля.

### API HWID-генератора

`POST https://provider.smproxy.io/public/hwid-link` — без авторизации; поддерживает JSON и form-urlencoded.

| Поле запроса | Обязательно | Значение |
|---|---|---|
| `url` | Да | HTTP(S)-ссылка подписки. |
| `hwid` | Да | HWID целевого устройства SMProxy. |
| `type` | Нет | `crypt1` или `crypt2`; по умолчанию **crypt1**. |

Запрос по умолчанию: `{"url":"https://example.com/sub/abc","hwid":"DEVICE_HWID"}`.

Ответ по умолчанию:

```json
{"type":"crypt1","link":"smproxy://addhw/<payload>","cryptedPart":"<payload>"}
```

Для crypt2:

```sh
curl -X POST https://provider.smproxy.io/public/hwid-link \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com/sub/abc","hwid":"DEVICE_HWID","type":"crypt2"}'
```

```json
{"type":"crypt2","link":"smproxy://addhw/crypt2/<payload>","cryptedPart":"<payload>"}
```

```sh
curl -X POST https://provider.smproxy.io/public/hwid-link \
  --data-urlencode 'url=https://example.com/sub/abc' \
  --data-urlencode 'hwid=DEVICE_HWID' \
  --data-urlencode 'type=crypt2'
```

Поле ответа `type` показывает использованное шифрование. `cryptedPart` — только зашифрованный JSON, без `addhw/` и `crypt2/`. Для импорта/QR используйте готовый `link`. Неизвестный тип возвращает HTTP 400. В [HWID-генераторе сайта](https://smproxy.io/link-hwid-ru.html) тоже есть выбор типа, по умолчанию crypt1.

## crypt2: локальное шифрование публичным ключом

Поддерживается начиная с Apple (iOS, macOS, tvOS) **3.0.45 (460)**, Android / Android TV **3.0.1 (596)** и Windows / Linux **2.0.21 (373)**. Старые версии не понимают `crypt2`: для них используйте `crypt1`. Старые ссылки `crypt1` и существующий API продолжают работать.

Панель или провайдер шифрует данные локально публичным ключом ниже, без запроса в API, регистрации и Provider ID. После расшифровки ограничения отдельных заголовков по активному Provider ID остаются прежними.

- Импорт / QR: `smproxy://crypt2/<payload>`; также поддерживается `smartvpn://crypt2/`.
- Значение HTTP-заголовка или метаданных в теле: `crypt2/<payload>`; для метаданных также допустим `crypt2:<payload>`.
- Маршрутизация: `smproxy://routing/onadd/crypt2/<payload>`; шифруется JSON профиля или URL источника.
- Шифруется исходный текст UTF-8, а не его Base64. Подписки, поддерживаемые ссылки отдельных серверов, списки и профили проходят ту же проверку импорта, что `crypt1`.
- Скрытие URL/конфига, резервные копии и передача на ТВ работают как для `crypt1`; существующая возможность активного провайдера снять скрытие через `hide-settings: 0` сохраняется.

При шифровании в генераторах сайта можно выбрать **crypt1** или **crypt2**. **По умолчанию выбран crypt1**: используется существующее API SMProxy. **crypt2 шифрует локально в браузере** опубликованным публичным ключом, без отправки исходных данных на сервер. Выбор доступен в генераторах зашифрованных ссылок, Base64 и WireGuard/AmneziaWG. Привязка к устройству `addhw` по-прежнему использует существующее API. Для crypt2 нужны Android/Android TV со сборки 596, Windows/Linux 2.0.21 (373) или Apple 3.0.45 (460). См. [формат crypt2 и примеры](deep-links-smproxy.md#crypt2).

### Публичный ключ

Сохраните полный SPKI PEM в `crypt2-public.pem`. Его можно распространять. **Не генерируйте свою пару взамен этой**: приложения расшифровывают соответствующим приватным ключом. ID ключа: `b9e3c20a4eaedb4d` — первые восемь байт SHA-256 от DER SPKI.

```pem
-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEA0er4HtHHZXM0LV3XUyoi
26NdshuR/ypxRQpFGpwBXI6l4VWr6Leln+VG16OH1FaHLNhrSX3bPTlEi0ZsLiH1
D3WQsi7pFJsYl3/zBXHo/ExEfbJDcHWL+iW/xw2W5vCfAikKH0Rcikc4UpwE0Isp
v7PiAMHsBEBz6ymFIW8XGeWEJk/m9y3ve+TalimHXukQSiR9TrdRCHaoihi+PvxS
QZt0CVmiaLye3kEeZ0cP6SP8DQVA3FOLmrhv9Q9zoEn9w2bMFsZlpSQ4+sO9ekFJ
yv9lTc5vXATlNqrWw+yPlJFK9x6mRslVwfG8w6KfsEts2ywRgGifX/aWjGYBZ02K
6anJIAnr9EfXe/lzN5+mRfWGeR8cPO8tXB3RGrvpFfsL8v//xGoYAr38m93CIDIT
UQd3LvFgTo9xh1PAaSpQAziZZznPADqhH0SvYNbnWumbpGdk/yZjvxSsZfriavf3
4qIgAxdLrdXVp98f7cXiRR95bhoCPRyS+QaRZAP/pGlbAgMBAAE=
-----END PUBLIC KEY-----
```

Здесь опубликован только публичный ключ. Соответствующий приватный ключ встроен в приложения и не должен попадать в примеры для панелей. Это позволяет шифровать локально без передачи ключа расшифровки в код панели, но не исключает извлечение ключа из клиента. Шифрование не удостоверяет провайдера.

### Точный формат

1. Для каждой операции сгенерируйте новый случайный AES-ключ длиной 32 байта и nonce длиной 12 байт.
2. Зашифруйте AES-ключ RSA-3072 OAEP: хеш **SHA-256**, хеш MGF1 **SHA-256**, пустая label. Результат — ровно 384 байта. SHA-1 по умолчанию не подходит.
3. Зашифруйте исходный текст UTF-8 через AES-256-GCM, используя этот ключ, nonce, тег длиной 16 байт и AAD — ровно 14 ASCII-байт `SMProxy crypt2`, без переноса строки/NUL.
4. Соедините **байты**: `keyId[8] || wrappedKey[384] || nonce[12] || ciphertext[N] || tag[16]`. Общая длина — `N + 420`. ID — байты `b9 e3 c2 0a 4e ae db 4d`, а не текст hex.
5. Закодируйте URL-safe Base64 без padding. Добавьте `smproxy://crypt2/` для импорта или `crypt2/` для метаданных. Принимаются также стандартный Base64 и padding. Предварительно кодировать исходный текст в Base64 или percent-encoding не нужно.

AES-ключ/nonce нельзя переиспользовать. Неизвестный ID, повреждение конверта, ошибка OAEP/GCM или неверный UTF-8 отклоняются. Результат каждый раз разный; проверять нужно расшифрованный текст, а не совпадение шифротекста. `crypt2` не является подписью.

### Примеры локального шифрования

Примеры читают только `crypt2-public.pem`, выводят готовую ссылку и не требуют приватного ключа или сетевого запроса. Для заголовка замените начало `smproxy://crypt2/` на `crypt2/`; для маршрутизации добавьте полученное значение после `smproxy://routing/onadd/`.

### Node.js (стандартная библиотека)

```javascript
// Node.js standard library; reads only the public key.
const crypto = require('node:crypto');
const fs = require('node:fs');
function encryptCrypt2(text, publicPem) {
  const publicKey = crypto.createPublicKey(publicPem);
  const spki = publicKey.export({ type: 'spki', format: 'der' });
  const keyId = crypto.createHash('sha256').update(spki).digest().subarray(0, 8);
  const key = crypto.randomBytes(32), nonce = crypto.randomBytes(12);
  const wrapped = crypto.publicEncrypt({ key: publicKey, padding: crypto.constants.RSA_PKCS1_OAEP_PADDING, oaepHash: 'sha256' }, key);
  if (wrapped.length !== 384) throw new Error('SMProxy crypt2 requires its RSA-3072 public key');
  const cipher = crypto.createCipheriv('aes-256-gcm', key, nonce);
  cipher.setAAD(Buffer.from('SMProxy crypt2', 'utf8'));
  const body = Buffer.concat([cipher.update(text, 'utf8'), cipher.final()]);
  return 'smproxy://crypt2/' + Buffer.concat([keyId, wrapped, nonce, body, cipher.getAuthTag()]).toString('base64url');
}
module.exports = { encryptCrypt2 };
if (require.main === module) {
  if (process.argv.length !== 4) throw new Error('Usage: node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"');
  console.log(encryptCrypt2(process.argv[3], fs.readFileSync(process.argv[2], 'utf8')));
}
```

```sh
node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"
```

### Python 3 + cryptography

```python
# pip install cryptography
import base64, hashlib, os, sys
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_crypt2(text, public_pem):
    public = serialization.load_pem_public_key(public_pem)
    spki = public.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    kid = hashlib.sha256(spki).digest()[:8]
    key, nonce = os.urandom(32), os.urandom(12)
    wrapped = public.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    if len(wrapped) != 384:
        raise ValueError('SMProxy crypt2 requires its RSA-3072 public key')
    sealed = AESGCM(key).encrypt(nonce, text.encode('utf-8'), b'SMProxy crypt2')
    payload = base64.urlsafe_b64encode(kid + wrapped + nonce + sealed).decode().rstrip('=')
    return 'smproxy://crypt2/' + payload

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"')
    with open(sys.argv[1], 'rb') as f:
        print(encrypt_crypt2(sys.argv[2], f.read()))
```

```sh
python -m pip install cryptography
python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"
```

### Go (стандартная библиотека)

```go
package main

import (
    "crypto/aes"
    "crypto/cipher"
    "crypto/rand"
    "crypto/rsa"
    "crypto/sha256"
    "crypto/x509"
    "encoding/base64"
    "encoding/pem"
    "fmt"
    "io"
    "os"
)

func encryptCrypt2(text string, publicPEM []byte) (string, error) {
    block, _ := pem.Decode(publicPEM)
    if block == nil { return "", fmt.Errorf("invalid public key") }
    parsed, err := x509.ParsePKIXPublicKey(block.Bytes)
    if err != nil { return "", err }
    public, ok := parsed.(*rsa.PublicKey)
    if !ok || public.Size() != 384 { return "", fmt.Errorf("RSA-3072 public key required") }
    kid := sha256.Sum256(block.Bytes)
    key, nonce := make([]byte, 32), make([]byte, 12)
    if _, err = io.ReadFull(rand.Reader, key); err != nil { return "", err }
    if _, err = io.ReadFull(rand.Reader, nonce); err != nil { return "", err }
    wrapped, err := rsa.EncryptOAEP(sha256.New(), rand.Reader, public, key, nil)
    if err != nil { return "", err }
    blockCipher, err := aes.NewCipher(key)
    if err != nil { return "", err }
    gcm, err := cipher.NewGCM(blockCipher)
    if err != nil { return "", err }
    out := append([]byte{}, kid[:8]...)
    out = append(out, wrapped...)
    out = append(out, nonce...)
    out = gcm.Seal(out, nonce, []byte(text), []byte("SMProxy crypt2"))
    return "smproxy://crypt2/" + base64.RawURLEncoding.EncodeToString(out), nil
}

func main() {
    if len(os.Args) != 3 { panic("Usage: go run encrypt-crypt2.go crypt2-public.pem URL") }
    public, err := os.ReadFile(os.Args[1]); if err != nil { panic(err) }
    link, err := encryptCrypt2(os.Args[2], public); if err != nil { panic(err) }
    fmt.Println(link)
}
```

```sh
go run encrypt-crypt2.go crypt2-public.pem "https://example.com/sub/abc"
```

### PHP 8.5+ + OpenSSL

```php
<?php
// PHP 8.5+ with OpenSSL: the final parameter explicitly selects OAEP SHA-256.
function encryptCrypt2(string $text, string $publicPem): string {
    $public = openssl_pkey_get_public($publicPem);
    if ($public === false) throw new RuntimeException('Invalid public key');
    $details = openssl_pkey_get_details($public);
    if ($details === false || $details['type'] !== OPENSSL_KEYTYPE_RSA || $details['bits'] !== 3072) {
        throw new RuntimeException('RSA-3072 public key required');
    }
    $spki = base64_decode(preg_replace('/-----[^-]+-----|\s/', '', $details['key']), true);
    $kid = substr(hash('sha256', $spki, true), 0, 8);
    $key = random_bytes(32); $nonce = random_bytes(12);
    if (!openssl_public_encrypt($key, $wrapped, $public, OPENSSL_PKCS1_OAEP_PADDING, 'sha256')) {
        throw new RuntimeException('RSA encryption failed');
    }
    $body = openssl_encrypt($text, 'aes-256-gcm', $key, OPENSSL_RAW_DATA, $nonce, $tag, 'SMProxy crypt2', 16);
    if ($body === false) throw new RuntimeException('AES encryption failed');
    return 'smproxy://crypt2/' . rtrim(strtr(base64_encode($kid . $wrapped . $nonce . $body . $tag), '+/', '-_'), '=');
}
if ($argc !== 3) throw new RuntimeException('Usage: php encrypt-crypt2.php crypt2-public.pem URL');
echo encryptCrypt2($argv[2], file_get_contents($argv[1])) . PHP_EOL;
```

```sh
php encrypt-crypt2.php crypt2-public.pem "https://example.com/sub/abc"
```

В PHP до 8.5 эта встроенная функция не позволяет выбрать нужный хеш OAEP: используйте библиотеку с явными OAEP SHA-256/MGF1 SHA-256 вместо смены padding. [Документация PHP](https://www.php.net/manual/en/function.openssl-public-encrypt.php).


[crypt2-public.pem](../assets/crypt2/crypt2-public.pem) · [Node.js](../assets/crypt2/encrypt-crypt2.js) · [Python](../assets/crypt2/encrypt-crypt2.py) · [Go](../assets/crypt2/encrypt-crypt2.go) · [PHP](../assets/crypt2/encrypt-crypt2.php) · [Test vectors](../assets/crypt2/test-vectors.json)

## NaiveProxy, Mieru и HTTP/HTTPS-прокси

SMProxy поддерживает эти протоколы на Android и Android TV, iPhone и iPad, macOS, Apple TV, Windows и Linux. Используются обычные подписки, профили маршрутизации, DNS и импорт. Для добавления собственного сервера активный Provider ID не требуется.

| Ссылка | Транспорт и параметры |
|---|---|
| `naive+https://user:password@proxy.example:443?sni=proxy.example#Name` | NaiveProxy поверх HTTPS/HTTP/2 с сетевым стеком Chromium/Cronet. `naive://` — синоним; порт по умолчанию 443. Логин и пароль обязательны. |
| `mieru://<official-base64-protobuf>` | Официальная ссылка Mieru с полными профилями и несколькими серверами. |
| `mierus://user:password@proxy.example?profile=Example&port=8443&protocol=TCP` | Официальная простая ссылка Mieru. Поддерживаются серверные транспорты TCP и UDP; собственный мультиплексор Mieru и параметры профиля сохраняются. |
| `http-proxy://user:password@proxy.example:8080#Name` | Обычный HTTP CONNECT-прокси; авторизация необязательна, порт по умолчанию 8080. |
| `https-proxy://user:password@proxy.example:443?sni=proxy.example#Name` | HTTP CONNECT поверх TLS; авторизация необязательна, порт по умолчанию 443. Проверка сертификата обязательна. |

Логин, пароль, значения параметров и имя кодируются percent-encoding; IPv6 указывается в квадратных скобках. `certificate=` может содержать явно заданный PEM-сертификат доверенного центра для своего сервера. NaiveProxy и HTTPS-прокси отклоняют `insecure=1` и `insecure=true`.

Обычные ссылки `http://` и `https://` остаются адресами подписок. Клиент не пытается автоматически превращать адрес подписки в адрес прокси.

NaiveProxy использует HTTP/2. Параметр `uot=1` включает UDP-over-TCP v2 только с совместимым сервером; без него этот транспорт не передаёт UDP. HTTP/HTTPS-прокси передают TCP, а не произвольный UDP. Их DNS-запросы идут по TCP или DoH согласно текущим правилам маршрутизации; ошибка не включает прямой резервный выход. Mieru передаёт TCP и UDP и использует свой мультиплексор вместо VLESS Mux. Смена сохранённого профиля маршрутизации, как и для остальных протоколов, применяется при следующем запуске туннеля.

Прямые ссылки, текстовые списки подписок, Base64, JSON-конфиги, QR-коды, файлы и оболочки SMProxy `crypt1`/`crypt2` проходят через общий импорт. При привязке к устройству проверка привязки сохраняется. Защищённые конфиги остаются скрытыми и не раскрываются через копирование, отправку или экспорт QR. Публичное API шифрования сохраняет параметр `type: "crypt1" | "crypt2"`; передавайте полную ссылку прокси без изменений в поле `url`.

## Sudoku, Snell 6 и TrustTunnel

Эти дополнения подготовлены для следующего выпуска клиента. Работает общий импорт из буфера, файла, изображения с QR-кодом и шифрованной ссылки SMProxy. Браузерное расширение передаёт эти протоколы приложению SMProxy; самостоятельный режим браузера их не реализует.

| Протокол | Ссылка | Поддерживаемый режим |
|---|---|---|
| TrustTunnel | `tt://?BASE64URL_TLV` | Официальные ссылки v0/v1/v2; TLS с HTTP/2 или HTTP/3 CONNECT и UDP2. Проверка сертификатов включена. |
| Snell 6 | `snell://EXAMPLE_PSK_CHANGE_ME@server.example:443?version=6&mode=default#Name` | TCP с аутентифицированным шифрованием, UDP внутри соединения. Также поддержан `mode=unshaped`, шифрование сохраняется. |
| Sudoku | `sudoku://BASE64URL_JSON` | TCP, маскировка HTTP/HTTPS (legacy, stream, poll, auto) и WebSocket; встроенные ASCII/entropy и направленные режимы, чистый или упакованный ответ, TCP и UDP-over-TCP. ChaCha20-Poly1305 или AES-128-GCM. |

Формат ссылки Snell явно задан SMProxy. Пароль PSK и имя нужно URL-кодировать, IPv6-адрес заключать в квадратные скобки. Ссылки Snell4/5 и небезопасные режимы без шифрования не принимаются.

В ссылке Sudoku находится JSON, закодированный в URL-safe Base64 без символов заполнения:

```json
{"n":"Example Sudoku","h":"server.example","p":443,"k":"EXAMPLE_SHARED_KEY_CHANGE_ME","a":"entropy","e":"chacha20-poly1305","x":true,"hd":true}
```

`x:true` означает упакованный ответ; false или отсутствие — чистый Sudoku-ответ. `hd:true` выбирает обычный TCP. Иначе `hm` задаёт `legacy` (по умолчанию), `stream`, `poll`, `auto` или `ws`. Для stream/poll/auto/ws поле `ht:true` включает HTTPS/WSS с проверкой сертификата; `hh` задаёт HTTP-хост, `hy` — корень пути (один сегмент, буквы/цифры/подчёркивание/дефис). Legacy — HTTP-префикс, а не CDN-туннель. `auto` пробует stream до 5 секунд, затем poll в пределах общего таймаута открытия 15 секунд; перехода на обычный TCP или обхода TLS нет. Поле `a`: `ascii`, `entropy`, `up_ascii_down_entropy` или `up_entropy_down_ascii`. Пользовательские таблицы и мультиплексирование сессий пока возвращают ошибку неподдерживаемой настройки.

Пример данных для HTTPS-туннеля с проверкой сертификата:

```json
{"n":"Example Sudoku HTTPS","h":"server.example","p":443,"k":"EXAMPLE_SHARED_KEY_CHANGE_ME","hm":"auto","ht":true,"hh":"server.example","hy":"vpn","x":true}
```

На сервере должны быть включены совместимый HTTP-режим и тот же корень пути; для TLS нужен действительный сертификат выбранного хоста. Legacy не поддерживает `ht:true`.

TrustTunnel поддерживает HTTP/2 и HTTP/3 (UDP/QUIC до сервера), выбранные официальным полем ссылки. В HTTP/3 используется стандартный TLS; произвольный TLS-отпечаток не принимается. Anti-DPI/client-random параметры, неподдерживаемые TLS-профили и `tt`-ссылки только на подписку отклоняются. Нужна ссылка сервера с учётными данными. Неподдерживаемые настройки вызывают видимую ошибку, а не молча отбрасываются; прямой обход туннеля не включается.

Фильтры страны/протокола/транспорта, автовыбор, цепочки и скрытие технических подписей работают по общим правилам. Проверки доступности и ручная диагностика идут через выбранный туннель. Отдельная VPN-служба для новых протоколов не создаётся.

## ShadowQUIC и Hysteria 2 Gecko

ShadowQUIC — отдельный прокси-протокол поверх QUIC с JLS-аутентификацией. Импортируйте ссылку явного формата SMProxy:

```text
shadowquic://USER:PASSWORD@server.example:443?sni=cover.example&alpn=h3&udp-over-stream=1#Name
```

Параметр `alpn` задаёт ALPN сервера: например `alpn=custom-quic` или упорядоченный список `alpn=custom%2F1%2Ch3`. Без параметра используется `h3`; явно пустое значение отклоняется.

Логин, пароль и имя кодируются percent-encoding; IPv6-адрес заключается в квадратные скобки. `sni` — имя маскировки на сервере; поддержан также `server-name`. `udp-over-stream=1` передаёт UDP через QUIC-потоки, `0` или отсутствие параметра выбирает датаграммы; `over-stream` — совместимый псевдоним. Обычный режим ограничен 1100 байтами полезной UDP-нагрузки; для более крупных пакетов выбирайте потоки. Неизвестные/повторяющиеся параметры и включённый `zero-rtt` отклоняются. 0-RTT в SMProxy отключён. Нужен доступный UDP; это не прокси HTTP/3 CONNECT.

Gecko — экспериментальная маскировка Hysteria 2, а не отдельный протокол. Используется обычная ссылка:

```text
hysteria2://PASSWORD@server.example:443?sni=server.example&obfs=gecko&obfs-password=EXAMPLE_OBFS_PASSWORD#Name
```

Режим Gecko и пароль маскировки должны совпадать на обеих сторонах. Gecko добавляет дробление и случайное дополнение QUIC-рукопожатия поверх Salamander. В SMProxy диапазон размеров — 512–1200 байт. `obfs=salamander` сохраняет прежний режим; неизвестная маскировка и пустой пароль не игнорируются. TLS-проверка сертификата сохраняется. Ссылки проходят обычный импорт, подписки, QR-коды, изображения с QR-кодом и шифрованный импорт; функции доступности и маршрутизации остаются общими.
