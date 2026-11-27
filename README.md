# Russian Android Apps

Коллекция **Android package names российских и ориентированных на российский рынок приложений** для
per-app routing / per-app-proxy.

Проект предназначен в первую очередь для использования с **INCY**, но списки можно использовать
и в других Android-клиентах, поддерживающих маршрутизацию по package name.

> ⚠️ Это curated-список, а не автоматический определитель национальности приложения.
> Наличие package name в списке означает, что приложение было отнесено к российским/российско-ориентированным
> сервисам по открытым источникам или ручной проверке.

## Содержимое

Сейчас в базе: **559 уникальных package names**.

Основной список:

```text
apps/all.txt
```

Категории:

| Файл              | Категория | Количество |
|-------------------|-----------|-----------:|
| `apps/yandex.txt` | Яндекс    |         52 |\n| `apps/vk-mail-ok.txt` | VK / Mail / Одноклассники / Дзен | 38 |\n| `apps/banks.txt` | Банки и финансы | 60 |\n| `apps/government.txt` | Государственные сервисы | 53 |\n| `apps/marketplaces.txt` | Маркетплейсы и онлайн-торговля | 53 |\n| `apps/retail-food.txt` | Ритейл и еда | 28 |\n| `apps/telecom.txt` | Операторы и связь | 38 |\n| `apps/transport.txt` | Транспорт, такси и каршеринг | 18 |\n| `apps/media.txt` | Кино, музыка, книги и медиа | 34 |\n| `apps/health.txt` | Медицина и аптеки | 5 |\n| `apps/business.txt` | Бизнес, работа и образование | 12 |\n| `apps/games.txt` | Игры и игровые сервисы | 2 |\n| `apps/energy.txt` | АЗС и энергетика | 5 |\n| `apps/security-it.txt` | IT, безопасность и инфраструктура | 8 |\n| `apps/other.txt` | Прочие российские приложения | 151 |\n
## Использование с INCY

Для режима, когда российские приложения должны идти через прокси:

```text
per-app-proxy-enable: 1
per-app-proxy-mode: proxy
per-app-proxy-list: https://raw.githubusercontent.com/lanakod/russian-android-apps/master/apps/all.txt
```

Если задача обратная — **российские приложения напрямую, остальные через VPN**, используйте режим `bypass`:

```text
per-app-proxy-enable: 1
per-app-proxy-mode: bypass
per-app-proxy-list: https://raw.githubusercontent.com/lanakod/russian-android-apps/master/apps/all.txt
```

Актуальные параметры INCY следует сверять с документацией проекта.

## Почему package names, а не `ru.*`

Нельзя считать российским приложение только потому, что его package name начинается с `ru.`.

Например, российские сервисы могут использовать:

```text
com.avito.android
com.wildberries.ru
com.yandex.searchapp
com.idamob.tinkoff.android
com.vkontakte.android
live.vkplay.app
```

Поэтому список составляется по конкретным package names.

## Структура

```text
.
├── apps/
│   ├── all.txt
│   ├── banks.txt
│   ├── business.txt
│   ├── energy.txt
│   ├── games.txt
│   ├── government.txt
│   ├── health.txt
│   ├── marketplaces.txt
│   ├── media.txt
│   ├── retail-food.txt
│   ├── security-it.txt
│   ├── telecom.txt
│   ├── transport.txt
│   ├── vk-mail-ok.txt
│   ├── yandex.txt
│   └── other.txt
├── README.md
└── .github/
    └── workflows/
```

## Источники и вдохновение

В качестве источников и ориентиров используются открытые проекты с Android package lists и
российскими rulesets, в частности:

- `legiz-ru/mihomo-rule-sets` — содержит `ru-app-list` для российских мобильных приложений;
- `legiz-ru/sb-rule-sets` — аналогичный `ru-app-list` для sing-box;
- `hiddify/Android-GFW-Apps` — fork базы Android package names с отдельными списками для регионов;
- собственный curated-список проекта.

`legiz-ru/mihomo-rule-sets` публикует `ru-app-list` как classical ruleset, а `sb-rule-sets` — Android
`ru-app-list` в JSON/SRS форматах.

## Принцип добавления приложения

Добавляйте приложение только если:

1. это российский сервис или сервис, ориентированный преимущественно на российский рынок;
2. известен реальный Android package name;
3. package name подтверждён хотя бы одним надёжным источником;
4. приложение не является просто зарубежным приложением с русской локализацией.

Не следует добавлять:

- все приложения с префиксом `ru.`;
- приложения только потому, что они доступны в RuStore;
- системные Android-пакеты;
- зарубежные приложения с русским интерфейсом;
- домены вместо Android package names.

## Обновление

Списки должны периодически проверяться: разработчики могут менять package name,
переименовывать приложения или разделять одно приложение на несколько.

Для production-использования рекомендуется фиксировать версию списка и обновлять его
контролируемо.

## Лицензия

Списки package names являются компиляцией данных из открытых источников.
Права на названия приложений, товарные знаки и сами приложения принадлежат их правообладателям.

Если в репозитории используются данные стороннего проекта, необходимо соблюдать его лицензию
и условия распространения исходных данных.
