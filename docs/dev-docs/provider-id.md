---
description: "Provider ID в SMProxy: идентификация провайдера, передача идентификатора в подписке и функции, требующие активного аккаунта."
---

# Provider ID

Provider ID связывает подписку с **аккаунтом провайдера**, чтобы провайдер видел **статистику использования** своей подписки. Для импорта подписок и подключения Provider ID не нужен. Активный аккаунт требуется для перечисленных ниже настроек от провайдера.

**Как передать (любой способ)**

1. Query в URL — `…?providerid=<ProviderID>`
2. Комментарий в теле подписки — строка `#providerid <ProviderID>`
3. HTTP-заголовок ответа — `providerid:` или `s-providerid:`

Если указано несколько — приоритет у **HTTP-заголовка**. Свой Provider ID (и возможность задать свой произвольный) вы получаете в кабинете провайдера — см. [кабинет провайдера](provider-portal.md).

Без Provider ID можно импортировать, обновлять подписки и подключаться. Требования к дополнительным настройкам приведены ниже и в [общем справочнике](what-needs-an-active-provider-id.md).

<!-- provider-gating:start -->
## 🔒Требует активного Provider ID

| Возможность | Ключи и назначение |
|---|---|
| Настройки приложения | `s-settings` — все ключи, включая автозапуск и автоподключение. [Контракт и полный реестр](provider-settings.md). |
| Обход и DNS от провайдера | `s-fragment`, `s-noise`, `s-noises`, `s-resolve`, `s-dns`; совместимые `fragmentation-*`, `noises-*`, `server-address-resolve-*`. Локальные настройки пользователя не требуют Provider ID. |
| Переезд и запасные адреса | `new-url`, `new-domain`, `fallback-url`, `fallback-domains`. Для переезда идентификатор действующего провайдера должен быть передан с ответом. |
| Кнопки провайдера | `s-siteurl`, `s-sitename`, `s-tgbot`, `x-tgbot` — сайт и Telegram. |
| Список серверов | `sort-order` — порядок; `serverDescription` — дополнительное описание сервера. |
| Баннер: текст и кнопка | `banner-text`, `banner-button-text`, `banner-button-url`. Совместимые названия: `sub-info-text`, `sub-info-button-text`, `sub-info-button-link`. |
| Баннер: цвета | `banner-bg-color`, `banner-button-color` — цвета `#RRGGBB`; `sub-info-color` — совместимый выбор фона. |
| Дополнительные контакты | `announce-url` — ссылка объявления; `support-email` — почта поддержки. Сам `announce` и обычный `support-url` доступны без активного Provider ID. |
| Размеры текста | `s-fonts`: `text`, `subscription-name`, `server-name`, `protocol`. Переопределяет оформление только этой подписки. |
| Плотность и отступы | `s-layout`: `density`, `card-padding-x`, `card-padding-y`, `info-gap`, `server-padding-y`, `server-gap`, `card-gap`. Действует только для этой подписки. |
| Продление и интерфейс окончания | `sub-expire`, `s-showexpire`, `sub-expire-button-text`, `sub-expire-button-link-site`, `sub-expire-button-link-tg`, совместимый `sub-expire-button-link`; `notification-subs-expire` — уведомления. Обычная дата окончания из `subscription-userinfo` доступна без Provider ID. |
| Скрытие настроек | `hide-settings`, совместимый `hide-url` — скрытие URL/просмотра конфигурации по указанию провайдера. Это отдельно от защиты импортированной шифрованной ссылки. |
| Приложения через VPN — Android | `per-app-proxy-enable`, `per-app-proxy-mode`, `per-app-proxy-list`, `per-app-proxy-list-set`, `per-app-proxy-list-invert`. На остальных платформах эти ключи не применяются. |

## ✓Работает и без Provider ID

| Ключ или возможность | Примечание |
|---|---|
| Импорт и подключение | Подписки по HTTP/HTTPS, текст/Base64, поддерживаемые серверные ссылки и JSON; сами протоколы, пользовательские цепочки и автовыбор не требуют Provider ID. |
| `profile-title`, `s-title`, совместимый `subscription-name` | Название подписки. Любой HTTP/HTTPS-источник остаётся отдельной обновляемой подпиской, даже без этих ключей и с одним сервером. |
| `profile-update-interval` | Интервал автообновления в часах. |
| `profile-web-page-url`, совместимый `homepage` | Веб-страница/личный кабинет. Не путать с провайдерскими `s-siteurl` / `s-sitename`. |
| `announce` | Текст объявления. Кликабельная ссылка `announce-url` требует активного Provider ID. |
| `support-url` | Ссылка поддержки. Не путать с `support-email`. |
| `subscription-userinfo` | Трафик, лимит и обычная дата окончания. `total=0` — безлимит. |
| `subid` | Стабильный идентификатор подписки. |
| `routing`, `autorouting`, `routing-update-url`, `routing-update-interval`, `routing-profile` | Профили маршрутизации, включая deep-link-команды. Совместимый `routing-enable` сохраняет те же ограничения и смысл. |
| `s-reconnect-on-update` | Переподключение после обновления подключённого сервера; переопределяет локальную настройку. |
| `s-reality-disable-pq` | Настройка совместимости REALITY ML-KEM. |
| `geoipurl`, `geositeurl` | Источники геобаз из ответа подписки. |
| Локальное оформление | Тема, размеры текста, плотность и отступы, выбранные самим пользователем. Provider ID нужен для переопределений `s-fonts` / `s-layout` / `s-actions` от провайдера. |

Активный Provider ID проверяется для конкретной подписки. Неизвестный или неактивный идентификатор не разрешает провайдерские переопределения. Подписка и подключение продолжают работать. Для полей с очисткой неактивного провайдера прежнее значение убирается; для остальных действует описанное в справочнике поведение конкретного ключа.

Требование активности одинаково для поддерживаемых каналов доставки: HTTP-заголовка, строки `#ключ: значение` в теле или кабинета провайдера. Это не означает, что каждый ключ доступен во всех каналах. В частности, `per-app-proxy-*` передавайте Android через HTTP-заголовки ответа подписки.

Форматы, значения и примеры: [метаданные, баннеры и оформление](subscription-metadata.md), [настройка панелей](panel-setup.md), [правило владения настройками](two-channels-one-rule-who-set-a-value-can-clear-it.md).
<!-- provider-gating:end -->
