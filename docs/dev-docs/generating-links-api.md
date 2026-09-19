# Генерация ссылок (API)

Две публичные точки на **provider.smproxy.io** превращают URL подписки в готовую к отправке ссылку `smproxy://`. Обе принимают **form-urlencoded или JSON**; обе возвращают `{ "link": "…" }`.

### Зашифрованная ссылка — `crypt1`
Прячет настоящий URL подписки внутри зашифрованной ссылки `smproxy://crypt1/…` (импортировать её может кто угодно, но URL остаётся скрытым).

`POST https://provider.smproxy.io/public/crypto-link`

| Параметр | Обязательный | Значение |
|---|---|---|
| `url` | да | Полный URL подписки или конфига |

Ответ `200`: `{ "link": "smproxy://crypt1/<encrypted>" }` · Ошибка `400`: `{ "error": "url required" }`

```bash
curl -X POST https://provider.smproxy.io/public/crypto-link \
     -d 'url=https://your-panel.example.com/sub/happ?token=…'
```

### Ссылка с привязкой к устройству — `addhw`
Привязывает подписку к HWID одного устройства — ссылка открывается только на нём (защита от передачи).

`POST https://provider.smproxy.io/public/hwid-link`

| Параметр | Обязательный | Значение |
|---|---|---|
| `hwid` | да | HWID целевого устройства (виден на экране «О программе») |
| `url` | да | Полный URL подписки или конфига |

Ответ `200`: `{ "link": "smproxy://addhw/<encrypted {u,h}>" }` · Ошибка `400`: `{ "error": "hwid and url required" }`

```bash
curl -X POST https://provider.smproxy.io/public/hwid-link \
     -d 'hwid=<HWID>' -d 'url=https://…'
```

Провайдеры, вошедшие в аккаунт, могут также сгенерировать эти ссылки на страницах портала **`/provider/crypto-link`** и **`/provider/hwid-link`** (форма: вставьте URL → получите ссылку и QR-код).
