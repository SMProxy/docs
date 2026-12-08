---
description: "Полный справочник для бэкенда SMProxy: стекло, размер подключения, кнопки действий, шрифты, отступы и разрешённые настройки приложения."
---

# Бэкенд: все настройки и оформление подписки

Проверено по исходникам Apple, Android и Windows/Linux 27.11.2026. Это справочник для реализации выдачи метаданных провайдером.

## Совместимость

- `s-actions`, изоляция `s-fonts`/`s-layout` и ограниченный `s-settings`: Android 615+, Apple 475+, Desktop 387+.
- `s-appearance`: реализованы начиная с Android 619 / Apple 479 / Desktop 391. Android618 / Apple478 / Desktop390 их не содержат. Доступность конкретной сборки зависит от канала распространения и ревью; выдавайте поля по номеру сборки клиента.

## Куда класть параметры

| Заголовок | Что меняет | Область |
|---|---|---|
| `s-appearance` | Стекло карточки/круга, размер главной кнопки | Только эта подписка |
| `s-actions` | Проверить, Личный кабинет, Поддержка | Только эта подписка |
| `s-fonts` | Размеры текста | Только эта подписка |
| `s-layout` | Плотность списка и отступы | Только эта подписка |
| `s-settings` | 19 общих настроек приложения из таблицы ниже | Сохранённые настройки приложения; только от выбранной подписки |

Все перечисленные заголовки требуют активного Provider ID. Используйте HTTP-заголовки ответа **маршрута подписки**, не всех ответов сайта. Допустимы одноимённые строки `#имя: значение` в теле, включая Base64-кодированную подписку. HTTP побеждает тело. Не заворачивайте JSON в дополнительный Base64. Существующее шифрование метаданных сохраняется.

## Готовый пример ответа

```http
s-providerid: YOUR_ACTIVE_PROVIDER_ID
s-appearance: {"glass":2,"connect-scale":85}
s-fonts: {"text":100,"subscription-name":90,"server-name":90,"protocol":95}
s-layout: {"density":"compact","card-padding-x":8,"info-gap":2,"server-gap":0}
s-actions: {"check":{"button":true,"scale":100,"size":0,"style":"glass"},"account":{"button":true,"scale":100,"size":0,"style":"glass"},"support":{"button":true,"scale":100,"size":0,"style":"glass"}}
s-settings: {"version":1,"settings":{"autoConnect":true,"launchAtLogin":true,"launchAtBoot":true}}
```

Не отправляйте все значения «на всякий случай»: отсутствующее поле оставляет пользователю его локальный выбор.

## s-appearance

| Поле | Тип / диапазон | Результат |
|---|---|---|
| `glass` | integer 0…2 | 0 выключено, 1 умеренное, 2 выраженное |
| `connect-scale` | number 75…125, проценты | 85 = 85% исходного диаметра и занимаемого места; fallback 100% |

Стекло влияет только на карточку этой подписки и круг подключения при выборе её сервера. Навигация и соседние подписки не меняются. Размеры списка, кнопок действий и текста задаются отдельно. Без `glass` — локальная интенсивность, без `connect-scale` — 100%. Системные accessibility-настройки имеют приоритет. `null` = нет override; `glass:0` = явное отключение. JSON до 8192 UTF-8 байт без CR/LF; неверное известное поле отклоняет весь объект, неизвестные поля игнорируются.

[JSON Schema](../assets/subscription-appearance-v1.schema.json).

## s-actions — три независимых действия

Корневые ключи `check`, `account`, `support` содержат объекты с такими полями:

| Поле | Тип / диапазон | Результат |
|---|---|---|
| `button` | boolean | true — кнопка, false — ссылка |
| `scale` | number 75…150, проценты | Размер надписи; 110 = 110%, не 1.1 |
| `size` | integer 0…2 | 0 компактная, 1 обычная, 2 крупная; только при button:true |
| `style` | string: glass, filled, outline | Стекло, заливка, контур; только при button:true |

Без override: ссылка, scale100, size0, styleglass (или сохранённая пользователем настройка). Изменение одного шрифта не превращает ссылку в кнопку. Кабинет и поддержка принадлежат своей карточке; «Проверить» — подписке выбранного сервера. JSON до 8192 байт без CR/LF; неверное известное поле отклоняет весь объект.

## s-fonts

Все четыре поля — числа 60…120 процентов: `text`, `subscription-name`, `server-name`, `protocol`. Например `{"text":100,"server-name":90}`. Это множители размеров соответствующих надписей, не команда изменения глобальных предпочтений. Неизвестные и невалидные отдельные поля игнорируются; не отправляйте проценты строкой.

## s-layout

| Поле | Тип / диапазон |
|---|---|
| `density` | compact / normal / comfortable |
| `card-padding-x` | number 6…24 |
| `card-padding-y` | number 0…16 |
| `info-gap` | number 0…12 |
| `server-padding-y` | number 2…16 |
| `server-gap` | number 0…12 |
| `card-gap` | number 0…24 |

Размеры — логические единицы платформы (pt/dp/CSS px). Явные числовые поля перекрывают preset density. Если density не задана, базой остаются локальные отступы; неверные отдельные значения игнорируются. Мобильные и desktop preset сохраняют плотность своей платформы.

## s-settings — полный разрешённый список

Формат: `{"version":1,"settings":{...}}`. Не добавляйте сюда action.*, layout.*, glassLevel, шрифты, DNS, обход или адреса серверов: они не являются глобальными provisioning-ключами. Неизвестные и неподдерживаемые платформой ключи игнорируются; неверный тип известного поля отменяет команду до записи. JSON до 32768 UTF-8 байт, без CR/LF. null/отсутствие не меняют сохранённое значение.

| Ключ | Тип / диапазон | Платформы |
|---|---|---|
| `autoConnect` | boolean | Apple, Android, Windows/Linux |
| `autoConnectOnWifi` | boolean | Apple, Android |
| `autoConnectOnMobile` | boolean | Apple, Android |
| `launchAtLogin` | boolean | Apple, Windows/Linux |
| `liveActivityEnabled` | boolean | Apple |
| `silentReconnect` | boolean | Apple, Android |
| `disconnectOnTaskRemoved` | boolean | Android625+; default `true` from631 (`false` in625–630); explicit saved values are preserved |
| `enableTrafficStats` | boolean | Apple, Android, Windows/Linux |
| `appTextSize` | integer; -3…3 | Apple |
| `theme` | string: `system`, `light`, `dark` | Apple, Android, Windows/Linux |
| `subAutoRefresh` | boolean | Apple, Android, Windows/Linux |
| `subRefreshOnOpen` | boolean | Apple, Android, Windows/Linux |
| `collapsibleSubs` | boolean | Apple, Android, Windows/Linux |
| `showSpeed` | boolean | Apple, Android, Windows/Linux |
| `showSessionTraffic` | boolean | Apple, Android, Windows/Linux |
| `launchAtBoot` | boolean | Android |
| `autoConnectDelaySeconds` | integer; 0…300 | Windows/Linux |
| `appLanguage` | string: `system`, `ru`, `en` | Apple, Android, Windows/Linux |
| `showInMenuBar` | boolean | Apple |

Apple launchAtLogin — только Mac Catalyst; showInMenuBar — Mac. Разрешения ОС/регистрация автозапуска могут отказать. Команда не обходит ручное отключение, чужой VPN или системное разрешение и не обещает немедленного подключения. Удаление s-settings **не откатывает** уже сохранённые предпочтения. На Android запись настроек выполняет UI-процесс, не фоновый :vpn.

## Приоритет и очистка

Оформление — overlay: активная подписка перекрывает локальный fallback только указанными полями. Две подписки одного провайдера независимы. Удаление заголовка/поля или деактивация провайдера возвращает локальное оформление. s-settings — отдельная модель: явная запись сохранённых общих предпочтений, не overlay.

Для смены одного поля внутри JSON отправляйте полный желаемый объект этого заголовка: объект заменяется целиком, это не JSON Merge Patch. HTTP-заголовок имеет приоритет над одноимённой строкой в теле подписки.

Не присылайте персональные URL/HWID/ключи в публичных примерах.

На tvOS главная кнопка прямоугольная: масштабируется её оформление, штатная область фокуса пульта сохраняется.
