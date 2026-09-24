# Что требует активного Provider ID

Одно место вместо поиска значков 🔒. **Активный** — значит Provider ID, присланный с подпиской, принадлежит действующему аккаунту провайдера. Без этого ключи из первой таблицы просто игнорируются, сама подписка продолжает работать.

## 🔒Требует активного Provider ID

| Область | Ключи |
|---|---|
| Обход блокировок | `s-fragment` `s-noise` `s-noises` `s-resolve` `s-dns` — и их аналоги из INCY/Happ `fragmentation-*` `noises-*` `server-address-resolve-*` |
| Переезд и запасные адреса | `new-url` `new-domain` `fallback-url` `fallback-domains` |
| Брендинг провайдера | `s-siteurl` `s-sitename` `s-tgbot` `x-tgbot` `sort-order` `serverDescription` |
| Баннер и контакты | `banner-text` `banner-button-text` `banner-button-url` `banner-bg-color` `banner-button-color` `announce-url` `support-email` |
| Интерфейс окончания подписки | `sub-expire` `s-showexpire` `sub-expire-button-text` `sub-expire-button-link-site` `sub-expire-button-link-tg` `notification-subs-expire` |
| Доступ | `hide-settings` |
| Прокси для приложений (Android) | `per-app-proxy-enable` `per-app-proxy-mode` `per-app-proxy-list` `per-app-proxy-list-set` `per-app-proxy-list-invert` |

## ✓Работает и без Provider ID

| Ключ | Примечание |
|---|---|
| `profile-title / s-title` | Название подписки |
| `profile-update-interval` | Интервал автообновления |
| `profile-web-page-url` | Веб-страница провайдера |
| `announce` | Сам текст объявления — но `announce-url` (кликабельность) требует активного провайдера |
| `support-url` | Ссылка на поддержку |
| `subscription-userinfo` | Квота и дата окончания |
| `subid` | Стабильный id подписки |
| `routing` `autorouting` `routing-update-url` `routing-update-interval` `routing-profile` | Профили маршрутизации, включая формы deep-link-команд — профиль несёт только правила, активный провайдер не нужен |
| `geoipurl / geositeurl` | Адреса гео-баз — только в ответе подписки |

Гейт работает одинаково независимо от того, как пришло значение: HTTP-заголовок, строка `#ключ:` в теле или кабинет провайдера.

Справочник отражает текущее поведение приложения. Точные правила формата/base64 для отдельных заголовков сверяйте с сервером перед публикацией.
