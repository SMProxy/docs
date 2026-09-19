# Портал провайдера

Самообслуживание на **provider.smproxy.io**:

| URL | Назначение |
|---|---|
| `provider.smproxy.io/provider/register` | Регистрация (email + пароль или Google) |
| `provider.smproxy.io/provider/login` | Вход |
| `provider.smproxy.io/provider/dashboard` | Ваш Provider ID и назначение своего ID |
| `provider.smproxy.io/provider/stats` | Статистика использования |
| `provider.smproxy.io/provider/messages` | Составление сообщений в приложении ([Сообщения и уведомления (только в SMProxy)](messages-notifications-smproxyexclusive.md)) |
| `provider.smproxy.io/provider/hwid-link` | Генерация привязанной к устройству ссылки `smproxy://addhw/…` |
| `provider.smproxy.io/provider/crypto-link` | Генерация зашифрованной ссылки `smproxy://crypt1/…` |
| `provider.smproxy.io/provider/domains` | Подтверждение доменов подписки ([Подтверждение домена — статистика без Provider ID](domain-verification-statistics-without-a-provider-id.md)) |
| `provider.smproxy.io/provider/notices` | Уведомления, которые вы получаете от нас |

**Статистика за 3 шага:** зарегистрируйтесь → скопируйте свой Provider ID (или задайте собственный) → передайте его в подписке в заголовке ответа `providerid` / `s-providerid`. После этого приложения ваших пользователей начнут наполнять статистику, которую вы видите в панели.
