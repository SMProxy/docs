# Настройки приложения от провайдера

Исправленное разделение областей: Android615, Apple3.0.50(475), Windows/Linux2.0.35(387). Неизвестные новым контрактам ключи старые клиенты могут игнорировать. Состояние доступности сборок в магазинах не меняет правила этого контракта.
`s-settings` — необязательный заголовок подписки с JSON-объектом. **Каждая настройка требует активного Provider ID**, переданного в том же ответе (`s-providerid`, совместимо `providerid`). Неизвестный или неактивный ID не даёт права менять настройки.

```http
s-providerid: YOUR_PROVIDER_ID
s-settings: {"version":1,"settings":{"autoConnect":true,"launchAtLogin":true,"launchAtBoot":true,"autoConnectOnWifi":true,"autoConnectOnMobile":false,"theme":"dark"}}
```

## Применение и приоритет

- Команда применяется при загрузке/обновлении **выбранной подписки**. При первой установке без выбранного сервера — первой подписки. Фоновое обновление другой подписки не меняет общие настройки.
- Это сохранение пользовательских настроек, а не блокировка интерфейса: пользователь может изменить их вручную. Следующий ответ выбранного активного провайдера может снова задать явно перечисленные значения. Отключение Provider ID запрещает новые изменения, но не сбрасывает уже сохранённые предпочтения.
- Отсутствующий заголовок, отсутствующий ключ и JSON `null` **ничего не меняют**. `false`, `0` и допустимая пустая строка — явные значения. Для boolean внутри JSON используются `true`/`false`, не строки и не числа.
- HTTP-заголовок главнее одноимённой строки `#s-settings: {...}` в тексте подписки, включая целиком Base64-кодированный список. Поддерживается существующее шифрование значений метаданных `crypt1/…` и `crypt2/…`. Сам JSON не оборачивать в Base64.
- Максимум 32768 байт UTF-8 после расшифровки; только однострочный JSON, без CR/LF. В строковых значениях максимум 4096 байт. Неизвестные ключи игнорируются. Неверный тип или недопустимое значение известного ключа отклоняет всю команду до записи настроек. Неподдерживаемые платформой настройки не применяются.
- Параметры ядра начинают действовать при следующем подключении. Команда не обходит ручное отключение VPN и не принуждает немедленно переподключаться. На Android настройки записывает процесс интерфейса; обновление из фонового VPN-процесса само по себе не применяет `s-settings`.
- Автозапуск: `launchAtBoot` — Android; `launchAtLogin` — Windows/Linux/macOS. На iOS/iPadOS/tvOS запуск при загрузке ОС недоступен. Разрешение VPN, системное подтверждение входа, уведомления и ограничения батареи по-прежнему контролирует ОС. Ошибка системной операции не выдаётся за успешный автозапуск.
- `s-settings` меняет общие настройки приложения. Существующие `s-fonts`, `s-layout`, `s-dns`, `s-fragment` и другие параметры подписки сохраняют свой отдельный контракт и приоритет при подключении к этой подписке. Маршрутизация и Android-списки приложений задаются существующими routing-/per-app-proxy-заголовками. Серверы, личные URL, HWID, аккаунты, ключи шифрования, удаление данных и команды экспорта не являются настройками этой команды.

## Полный реестр

В этом списке только 18 настроек поведения всего приложения. `launchAtLogin` и `showInMenuBar` из колонки Apple доступны только macOS.

[Машиночитаемая JSON Schema](https://docs.smproxy.io/assets/provider-settings-v1.schema.json).

| Ключ | Тип / допустимые значения | Платформы |
|---|---|---|
| `autoConnect` | boolean | Apple, Android, Windows/Linux |
| `autoConnectOnWifi` | boolean | Apple, Android |
| `autoConnectOnMobile` | boolean | Apple, Android |
| `launchAtLogin` | boolean | Apple, Windows/Linux |
| `liveActivityEnabled` | boolean | Apple |
| `silentReconnect` | boolean | Apple, Android |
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

Расширенные тайминги Android добавлены в сборке 614. Пустая строка возвращает встроенный тайминг; `*Sec` — секунды, `*Ms` — миллисекунды, `advLogSizeKb` — КБ. Значение должно быть положительным целым числом в строке.

## Оформление и параметры подписки

[Оформление подписки — s-fonts, s-layout, s-actions](subscription-appearance.md). Эти поля удалены из `s-settings`: они не должны менять другие подписки. DNS/обход/переподключение/интервал обновления также задаются их отдельными заголовками.

## Полная классификация локальных настроек

Все 98 локальных параметров проверены:18 приложение,41 подписка,39 только локально. Наличие параметра в локальных настройках или резервной копии не означает наличие удалённой команды. Параметры безопасности устройства, локальных прокси, диагностики и настройки ядра без отдельного контракта подписки не принимаются в `s-settings`. Они остаются доступными пользователю. Исключённые ключи игнорируются, а не переписывают глобальные предпочтения. Ранее сохранённые значения не сбрасываются автоматически.

| Параметр | Область | Передача |
|---|---|---|
| `autoConnect` | приложение | s-settings |
| `autoConnectOnWifi` | приложение | s-settings |
| `autoConnectOnMobile` | приложение | s-settings |
| `launchAtLogin` | приложение | s-settings |
| `liveActivityEnabled` | приложение | s-settings |
| `requireSignCheck` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `killSwitch` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `pingMode` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `pingUrl` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `pingMethod` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `silentReconnect` | приложение | s-settings |
| `enableTrafficStats` | приложение | s-settings |
| `textScale` | подписка | s-fonts: text |
| `subscriptionNameScale` | подписка | s-fonts: subscription-name |
| `serverNameScale` | подписка | s-fonts: server-name |
| `appTextSize` | приложение | s-settings |
| `theme` | приложение | s-settings |
| `mtu` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `advCheckTimeoutMs` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `allowUntrustedSubscriptionTLS` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `advLogSizeKb` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `neBufferKB` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `preferredIpType` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `socksEnabled` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `socksPort` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `socksUser` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `socksPassword` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `httpInboundEnabled` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `httpPort` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `proxyExternalBind` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `proxyBindAddress` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `localDnsEnabled` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `localDnsPort` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `dnsCapture` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `dohEnabled` | подписка | s-dns |
| `dohCascadeEnabled` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `dohUrl` | подписка | s-dns |
| `reconnectOnSubscriptionUpdate` | подписка | s-reconnect-on-update |
| `realityDisablePq` | подписка | s-reality-disable-pq |
| `fragmentEnabled` | подписка | s-fragment |
| `noiseEnabled` | подписка | s-noise |
| `noiseType` | подписка | s-noise |
| `noisePacket` | подписка | s-noise |
| `noiseDelay` | подписка | s-noise |
| `resolveAddressEnabled` | подписка | s-resolve |
| `resolveAddressDoh` | подписка | s-resolve |
| `resolveAddressBootstrapIP` | подписка | s-resolve |
| `fragmentPackets` | подписка | s-fragment |
| `fragmentLength` | подписка | s-fragment |
| `fragmentInterval` | подписка | s-fragment |
| `fragmentMaxSplit` | подписка | s-fragment |
| `muxEnabled` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `muxConcurrency` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `muxXudpConcurrency` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `muxXudpProxyUDP443` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `xmuxEnabled` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `xmuxMaxConcurrency` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `xmuxMaxConnections` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `subAutoRefresh` | приложение | s-settings |
| `subRefreshIntervalHours` | подписка | profile-update-interval |
| `subRefreshOnOpen` | приложение | s-settings |
| `collapsibleSubs` | приложение | s-settings |
| `showSpeed` | приложение | s-settings |
| `showSessionTraffic` | приложение | s-settings |
| `pingProxyMode` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `runMode` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `launchAtBoot` | приложение | s-settings |
| `autoConnectDelaySeconds` | приложение | s-settings |
| `advDnsTimeoutMs` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `appLanguage` | приложение | s-settings |
| `devMode` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `showInMenuBar` | приложение | s-settings |
| `protocolScale` | подписка | s-fonts: protocol |
| `layoutDensity` | подписка | s-layout: density |
| `layout.card-padding-x` | подписка | s-layout: card-padding-x |
| `layout.card-padding-y` | подписка | s-layout: card-padding-y |
| `layout.info-gap` | подписка | s-layout: info-gap |
| `layout.server-padding-y` | подписка | s-layout: server-padding-y |
| `layout.server-gap` | подписка | s-layout: server-gap |
| `layout.card-gap` | подписка | s-layout: card-gap |
| `action.check.button` | подписка | s-actions: check.button |
| `action.check.scale` | подписка | s-actions: check.scale |
| `action.check.size` | подписка | s-actions: check.size |
| `action.check.style` | подписка | s-actions: check.style |
| `action.account.button` | подписка | s-actions: account.button |
| `action.account.scale` | подписка | s-actions: account.scale |
| `action.account.size` | подписка | s-actions: account.size |
| `action.account.style` | подписка | s-actions: account.style |
| `action.support.button` | подписка | s-actions: support.button |
| `action.support.scale` | подписка | s-actions: support.scale |
| `action.support.size` | подписка | s-actions: support.size |
| `action.support.style` | подписка | s-actions: support.style |
| `advWifiReturnSec` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `advNetStableSec` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `advLostRecheckSec` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `advDupWindowSec` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |
| `advCoreStartSec` | только локально | Локальные настройки; конфигурация сервера — где поддерживается. |

[Полная инструкция для бэкенда: все параметры, типы и приоритеты](backend-settings.md).
