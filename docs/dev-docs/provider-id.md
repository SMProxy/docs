# Provider ID

Provider ID связывает подписку с **аккаунтом провайдера**, чтобы провайдер видел **статистику использования** своей подписки. Сам по себе он ничего **не** ограничивает — приложение полностью работает и без него, а статистика бесплатна. От него зависят управляемые провайдером **фрагментация TLS** ([Фрагментация TLS (обход DPI)](tls-fragmentation-dpi-bypass.md)), **DoH** (`s-dns`) и **описания серверов** ([Описание сервера](server-description.md)) — каждое учитывается только пока provider id **активен**.

**Как его передать** (любым из способов — если их несколько, побеждает заголовок):
1. **Параметр URL** — `…?providerid=<ProviderID>`
2. **Комментарий в теле** — строка `#providerid <ProviderID>` в теле подписки
3. **HTTP-заголовок** — `providerid:` или `s-providerid:`

Свой Provider ID (в том числе собственный, заданный вручную) вы получаете в портале провайдера — см. [Портал провайдера](provider-portal.md).

Без Provider ID подписка по-прежнему работает полностью; провайдер просто не получает статистику. Что именно **зависит** от активного Provider ID, перечислено ниже — та же таблица повторена в конце страницы для быстрой справки.

**Требуется активный Provider ID**

| Область | Ключи |
|---|---|
| Обход | `s-fragment`, `s-noise` / `s-noises`, `s-resolve`, `s-dns` (и их эквиваленты в INCY/Happ: `fragmentation-*`, `noises-*`, `server-address-resolve-*`) |
| Миграция и запасные адреса | `new-url`, `new-domain`, `fallback-url`, `fallback-domains` |
| Брендирование провайдера | `s-siteurl`, `s-sitename`, `s-tgbot` / `x-tgbot`, `sort-order`, `serverDescription` |
| Баннер и контакты | `banner-text`, `banner-button-text`, `banner-button-url`, `banner-bg-color`, `banner-button-color`, `announce-url`, `support-email` |
| Интерфейс истечения | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, `notification-subs-expire` |
| Доступ | `hide-settings` |

**Работает с Provider ID и без него**

| Ключ | Примечание |
|---|---|
| `profile-title` / `s-title` | Название подписки |
| `profile-update-interval` | Интервал автообновления (переопределяет настройку в приложении) |
| `profile-web-page-url` | Веб-страница провайдера |
| `announce` | Сам текст объявления — но `announce-url` (чтобы сделать его кликабельным) требует активного провайдера |
| `support-url` | Ссылка на поддержку |
| `subscription-userinfo` | Квота и дата истечения |
| `subid` | Стабильный идентификатор подписки |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Профили маршрутизации, включая формы команд deep-link — профиль несёт только правила, поэтому активный провайдер ему не нужен |
| `geoipurl` / `geositeurl` | Адреса гео-баз — только в ответе подписки (из аккаунта провайдера не применяются) |

Те же правила действуют независимо от того, как пришло значение — HTTP-заголовком, строкой `#key:` в теле или из аккаунта провайдера.
